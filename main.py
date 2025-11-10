import json
from pathlib import Path
from typing import Optional

import requests

from app import crud
from app.db import PRIMARY_DB_VENDOR
from app.models import create_tables
from scripts import oracle_setup

EXPORT_DIR = Path("exports")
FRONTEND_API_URL = "http://127.0.0.1:5001/api/pacientes"


def input_int(prompt: str) -> Optional[int]:
    value = input(prompt).strip()
    if not value:
        return None
    if not value.isdigit():
        print("Valor numerico invalido.")
        return None
    return int(value)


def listar_pacientes_cli() -> None:
    items = crud.list_pacientes()
    if not items:
        print("\nNenhum paciente cadastrado.\n")
        return
    print("\nID | Nome | Idade | Cidade | Telefone")
    print("-" * 60)
    for item in items:
        print(
            f"{item['id']:>2} | {item['nome']:<20} | "
            f"{item.get('idade') or '--':>3} | {item.get('cidade') or '--':<12} | "
            f"{item.get('telefone') or '--'}"
        )
    print()


def visualizar_paciente() -> None:
    pid = input_int("ID do paciente: ")
    if pid is None:
        return
    paciente = crud.get_paciente(pid)
    if not paciente:
        print("Paciente nao encontrado.")
        return
    print(json.dumps(paciente, ensure_ascii=False, indent=2))


def criar_paciente_cli() -> None:
    nome = input("Nome completo: ").strip()
    if not nome:
        print("Nome e obrigatorio.")
        return
    idade_str = input("Idade (opcional): ").strip()
    idade = int(idade_str) if idade_str.isdigit() else None
    cidade = input("Cidade: ").strip() or None
    telefone = input("Telefone: ").strip() or None
    new_id = crud.create_paciente(nome, idade, cidade, telefone)
    print(f"Paciente criado com ID {new_id}.")


def atualizar_paciente_cli() -> None:
    pid = input_int("ID do paciente para atualizar: ")
    if pid is None:
        return
    paciente = crud.get_paciente(pid)
    if not paciente:
        print("Paciente nao encontrado.")
        return
    print("Deixe o campo vazio para manter o valor atual.")
    nome = input(f"Nome [{paciente['nome']}]: ").strip() or paciente["nome"]
    idade_str = input(f"Idade [{paciente.get('idade') or ''}]: ").strip()
    idade = int(idade_str) if idade_str.isdigit() else paciente.get("idade")
    cidade = input(f"Cidade [{paciente.get('cidade') or ''}]: ").strip() or paciente.get("cidade")
    telefone = input(f"Telefone [{paciente.get('telefone') or ''}]: ").strip() or paciente.get("telefone")
    rows = crud.update_paciente(pid, nome, idade, cidade, telefone)
    print(f"{rows} registro(s) atualizado(s).")


def excluir_paciente_cli() -> None:
    pid = input_int("ID do paciente para excluir: ")
    if pid is None:
        return
    confirm = input(f"Confirma exclusao do paciente {pid}? (s/N): ").strip().lower()
    if confirm != "s":
        print("Operacao cancelada.")
        return
    rows = crud.delete_paciente(pid)
    if rows:
        print("Paciente excluido com sucesso.")
    else:
        print("Nenhum registro removido.")


def exportar_json_cli() -> None:
    data = crud.list_pacientes()
    if not data:
        print("Nenhum dado para exportar.")
        return
    EXPORT_DIR.mkdir(exist_ok=True)
    nome_default = EXPORT_DIR / "pacientes.json"
    fname = input(f"Nome do arquivo [{nome_default}]: ").strip() or str(nome_default)
    with open(fname, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Arquivo gerado em {fname}.")


def consumir_api_publica() -> None:
    print("Consumindo https://dog.ceo/api/breeds/image/random ...")
    try:
        response = requests.get("https://dog.ceo/api/breeds/image/random", timeout=10)
        response.raise_for_status()
        data = response.json()
        print("Imagem aleatoria:", data.get("message"))
    except Exception as exc:
        print("Falha ao consumir API publica:", exc)


def sincronizar_com_frontend() -> None:
    """
    Demonstra que CLI e front-end usam a mesma base:
    lista os pacientes via API Flask (quando estiver rodando).
    """
    try:
        response = requests.get(FRONTEND_API_URL, timeout=5)
        response.raise_for_status()
        print("Resposta do backend web/Front-end:")
        print(json.dumps(response.json(), ensure_ascii=False, indent=2))
    except Exception as exc:
        print(
            "Nao foi possivel consultar o backend Flask. "
            "Certifique-se de executar `flask --app app.api run --port 5001`."
        )
        print("Detalhes:", exc)


def submenu_pacientes() -> None:
    while True:
        print(
            """
===== MENU DE PACIENTES =====
1. Listar pacientes
2. Visualizar paciente por ID
3. Inserir novo paciente
4. Atualizar paciente existente
5. Excluir paciente
0. Voltar ao menu principal
"""
        )
        opc = input("Escolha: ").strip()
        if opc == "1":
            listar_pacientes_cli()
        elif opc == "2":
            visualizar_paciente()
        elif opc == "3":
            criar_paciente_cli()
        elif opc == "4":
            atualizar_paciente_cli()
        elif opc == "5":
            excluir_paciente_cli()
        elif opc == "0":
            break
        else:
            print("Opcao invalida.")


def submenu_integracoes() -> None:
    while True:
        print(
            """
===== MENU DE INTEGRACOES =====
1. Exportar pacientes para JSON
2. Consumir API publica (Dog API)
3. Consultar backend Flask (sincronismo com front-end)
4. Administrar schema Oracle (create/drop/seed)
0. Voltar ao menu principal
"""
        )
        opc = input("Escolha: ").strip()
        if opc == "1":
            exportar_json_cli()
        elif opc == "2":
            consumir_api_publica()
        elif opc == "3":
            sincronizar_com_frontend()
        elif opc == "4":
            administrar_oracle_cli()
        elif opc == "0":
            break
        else:
            print("Opcao invalida.")


def administrar_oracle_cli() -> None:
    if PRIMARY_DB_VENDOR != "oracle":
        print("Opcao valida apenas quando DB_VENDOR=oracle no arquivo .env.")
        return

    acao = input("Escolha a acao (create/drop/seed): ").strip().lower()
    if acao not in {"create", "drop", "seed"}:
        print("Acao invalida.")
        return

    try:
        oracle_setup.run_sql(acao)
    except Exception as exc:
        print("Erro ao executar script Oracle:", exc)


def menu() -> None:
    create_tables()
    while True:
        print(
            """
===== MENU PRINCIPAL =====
1. CRUD de Pacientes
2. Integracoes (JSON / APIs)
0. Sair
"""
        )
        opc = input("Escolha: ").strip()
        if opc == "1":
            submenu_pacientes()
        elif opc == "2":
            submenu_integracoes()
        elif opc == "0":
            print("Finalizando...")
            break
        else:
            print("Opcao invalida.")


if __name__ == "__main__":
    menu()
