# -*- coding: utf-8 -*-
from datetime import datetime
from typing import List, Dict, Tuple
from ..db.database import db, proximo_id
from ..utils.validators import (
    input_nao_vazio,
    validar_cpf,
    validar_email,
    validar_sexo,
    validar_data,
    validar_status_pessoa,
)

def criar_paciente() -> None:
    print("\n🧍 Cadastro de Paciente")
    try:
        nome = input_nao_vazio("Nome completo: ")
        cpf = input_nao_vazio("CPF (11 dígitos, apenas números): ")
        if not validar_cpf(cpf):
            raise ValueError("CPF inválido. Use exatamente 11 dígitos.")
        sexo = input_nao_vazio("Sexo (M/F/O): ").upper()
        if not validar_sexo(sexo):
            raise ValueError("Sexo inválido. Use M, F ou O.")
        data_nasc = input_nao_vazio("Data de nascimento (dd/mm/aaaa): ")
        if not validar_data(data_nasc, "%d/%m/%Y"):
            raise ValueError("Data inválida. Formato esperado: dd/mm/aaaa.")
        email = input("E-mail (opcional): ").strip()
        if email and not validar_email(email):
            raise ValueError("E-mail em formato inválido.")
        status = input("Status (ATIVO/INATIVO/FALECIDO) [ATIVO]: ").strip().upper() or "ATIVO"
        if not validar_status_pessoa(status):
            raise ValueError("Status inválido. Use ATIVO, INATIVO ou FALECIDO.")

        if any(p["cpf"] == cpf for p in db["pacientes"]):
            raise ValueError("Já existe paciente com este CPF.")

        novo = {
            "id": proximo_id(db["pacientes"]),
            "nome": nome,
            "cpf": cpf,
            "sexo": sexo,
            "data_nasc": data_nasc,
            "email": email or None,
            "status": status,
            "criado_em": datetime.now().isoformat(timespec="seconds"),
            "atualizado_em": None
        }
        db["pacientes"].append(novo)
    except Exception as e:
        print(f"❌ Erro ao inserir paciente: {e}")
    else:
        print("✅ Paciente cadastrado com sucesso!")
    finally:
        print("↩️  Retornando ao menu de pacientes.\n")

def listar_pacientes() -> None:
    print("\n📋 Lista de Pacientes")
    if not db["pacientes"]:
        print("(vazio)\n"); return
    for p in db["pacientes"]:
        print(f"ID {p['id']:>3} | {p['nome']} | CPF {p['cpf']} | {p['status']}")
    print()

def atualizar_paciente() -> None:
    print("\n✏️  Atualizar Paciente")
    try:
        pid = int(input_nao_vazio("ID do paciente: "))
        paciente = next((p for p in db["pacientes"] if p["id"] == pid), None)
        if not paciente:
            raise LookupError("Paciente não encontrado.")

        print("Deixe vazio para manter o valor atual.")
        nome = input(f"Nome [{paciente['nome']}]: ").strip() or paciente["nome"]
        email = input(f"E-mail [{paciente.get('email') or ''}]: ").strip() or paciente.get("email")
        status = input(f"Status (ATIVO/INATIVO/FALECIDO) [{paciente['status']}]: ").strip().upper() or paciente["status"]

        if email and not validar_email(email):
            raise ValueError("E-mail em formato inválido.")
        if not validar_status_pessoa(status):
            raise ValueError("Status inválido. Use ATIVO, INATIVO ou FALECIDO.")

        paciente["nome"] = nome
        paciente["email"] = email
        paciente["status"] = status
        paciente["atualizado_em"] = datetime.now().isoformat(timespec="seconds")
    except Exception as e:
        print(f"❌ Erro ao atualizar paciente: {e}")
    else:
        print("✅ Paciente atualizado!")
    finally:
        print("↩️  Retornando ao menu de pacientes.\n")

def excluir_paciente() -> None:
    print("\n🗑️  Excluir Paciente")
    try:
        pid = int(input_nao_vazio("ID do paciente: "))
        idx = next((i for i, p in enumerate(db["pacientes"]) if p["id"] == pid), None)
        if idx is None:
            raise LookupError("Paciente não encontrado.")

        if any(c["id_paciente"] == pid for c in db["consultas"]):
            raise ValueError("Paciente possui consultas relacionadas. Exclua/ajuste as consultas primeiro.")

        db["pacientes"].pop(idx)
    except Exception as e:
        print(f"❌ Erro ao excluir paciente: {e}")
    else:
        print("✅ Paciente excluído!")
    finally:
        print("↩️  Retornando ao menu de pacientes.\n")

def filtrar_pacientes_por_status(status: str) -> List[Dict]:
    return [p for p in db["pacientes"] if p["status"].upper() == status.upper()]

def pacientes_em_tuplas() -> List[Tuple[int, str, str]]:
    return [(p["id"], p["nome"], p["cpf"]) for p in db["pacientes"]]
