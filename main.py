import json
from app import crud
from app.models import create_tables
import requests

def menu():
    create_tables()
    while True:
        print("\n--- MENU PRINCIPAL ---")
        print("1 - Listar pacientes")
        print("2 - Ver paciente por ID")
        print("3 - Criar paciente")
        print("4 - Atualizar paciente")
        print("5 - Excluir paciente")
        print("6 - Exportar todos para JSON")
        print("7 - Consumir API pública (exemplo)")
        print("0 - Sair")
        opc = input("Escolha: ").strip()
        if opc == "1":
            items = crud.list_pacientes()
            if not items:
                print("Nenhum paciente cadastrado.")
            for it in items:
                print(it)
        elif opc == "2":
            pid = input("ID do paciente: ").strip()
            if pid.isdigit():
                p = crud.get_paciente(int(pid))
                print(p or "Paciente não encontrado.")
            else:
                print("ID inválido.")
        elif opc == "3":
            nome = input("Nome: ").strip()
            idade = input("Idade: ").strip()
            cidade = input("Cidade: ").strip()
            telefone = input("Telefone: ").strip()
            try:
                new_id = crud.create_paciente(nome, int(idade) if idade else None, cidade, telefone)
                print("Criado com id:", new_id)
            except Exception as e:
                print("Erro ao criar:", e)
        elif opc == "4":
            pid = input("ID: ").strip()
            if not pid.isdigit():
                print("ID inválido.")
                continue
            nome = input("Nome: ").strip()
            idade = input("Idade: ").strip()
            cidade = input("Cidade: ").strip()
            telefone = input("Telefone: ").strip()
            try:
                rows = crud.update_paciente(int(pid), nome, int(idade) if idade else None, cidade, telefone)
                print("Atualizados:", rows)
            except Exception as e:
                print("Erro:", e)
        elif opc == "5":
            pid = input("ID: ").strip()
            if not pid.isdigit():
                print("ID inválido.")
                continue
            try:
                rows = crud.delete_paciente(int(pid))
                print("Deletados:", rows)
            except Exception as e:
                print("Erro:", e)
        elif opc == "6":
            res = crud.list_pacientes()
            fname = input("Nome do arquivo json (ex: export.json): ").strip()
            if not fname:
                fname = "export.json"
            with open(fname, "w", encoding="utf-8") as f:
                json.dump(res, f, ensure_ascii=False, indent=2)
            print("Exportado para", fname)
        elif opc == "7":
            print("Buscando API pública de exemplo (https://api.publicapis.org/entries)...")
            try:
                r = requests.get("https://dog.ceo/api/breeds/image/random", timeout=10)
                data = r.json() 
                print("Imagem aleatória de cachorro:", data.get("message"))
            except Exception as e:
                print("Erro ao consumir API:", e)
        elif opc == "0":
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()