# -*- coding: utf-8 -*-
from datetime import datetime
from ..db.database import db, proximo_id
from ..utils.validators import (
    input_nao_vazio,
    validar_email,
    validar_tipo_profissional,
)

def criar_profissional() -> None:
    print("\n🧑‍⚕️ Cadastro de Profissional de Saúde")
    try:
        nome = input_nao_vazio("Nome completo: ")
        email = input_nao_vazio("E-mail: ")
        if not validar_email(email):
            raise ValueError("E-mail em formato inválido.")
        tipo = input_nao_vazio("Tipo (MEDICO/ENFERMEIRO/PSICOLOGO/FISIOTERAPEUTA): ").upper()
        if not validar_tipo_profissional(tipo):
            raise ValueError("Tipo inválido.")
        crm = input("CRM (opcional): ").strip() or None
        status = input("Status (ATIVO/INATIVO) [ATIVO]: ").strip().upper() or "ATIVO"
        if status not in {"ATIVO", "INATIVO"}:
            raise ValueError("Status inválido. Use ATIVO ou INATIVO.")

        if any(p["email"].lower() == email.lower() for p in db["profissionais"]):
            raise ValueError("Já existe profissional com este e-mail.")

        novo = {
            "id": proximo_id(db["profissionais"]),
            "nome": nome,
            "email": email,
            "tipo": tipo,
            "crm": crm,
            "status": status,
            "criado_em": datetime.now().isoformat(timespec="seconds"),
            "atualizado_em": None
        }
        db["profissionais"].append(novo)
    except Exception as e:
        print(f"❌ Erro ao inserir profissional: {e}")
    else:
        print("✅ Profissional cadastrado com sucesso!")
    finally:
        print("↩️  Retornando ao menu de profissionais.\n")

def listar_profissionais() -> None:
    print("\n📋 Lista de Profissionais")
    if not db["profissionais"]:
        print("(vazio)\n"); return
    for p in db["profissionais"]:
        print(f"ID {p['id']:>3} | {p['nome']} | {p['tipo']} | {p['email']} | {p['status']}")
    print()

def atualizar_profissional() -> None:
    print("\n✏️  Atualizar Profissional")
    try:
        pid = int(input_nao_vazio("ID do profissional: "))
        prof = next((p for p in db["profissionais"] if p["id"] == pid), None)
        if not prof:
            raise LookupError("Profissional não encontrado.")

        print("Deixe vazio para manter o valor atual.")
        nome = input(f"Nome [{prof['nome']}]: ").strip() or prof["nome"]
        email = input(f"E-mail [{prof['email']}]: ").strip() or prof["email"]
        tipo = input(f"Tipo (MEDICO/ENFERMEIRO/PSICOLOGO/FISIOTERAPEUTA) [{prof['tipo']}]: ").strip().upper() or prof["tipo"]
        status = input(f"Status (ATIVO/INATIVO) [{prof['status']}]: ").strip().upper() or prof["status"]

        if not validar_email(email):
            raise ValueError("E-mail em formato inválido.")
        if not validar_tipo_profissional(tipo):
            raise ValueError("Tipo inválido.")
        if status not in {"ATIVO", "INATIVO"}:
            raise ValueError("Status inválido.")

        if any(p["email"].lower() == email.lower() and p["id"] != pid for p in db["profissionais"]):
            raise ValueError("Outro profissional já usa este e-mail.")

        prof["nome"] = nome
        prof["email"] = email
        prof["tipo"] = tipo
        prof["status"] = status
        prof["atualizado_em"] = datetime.now().isoformat(timespec="seconds")
    except Exception as e:
        print(f"❌ Erro ao atualizar profissional: {e}")
    else:
        print("✅ Profissional atualizado!")
    finally:
        print("↩️  Retornando ao menu de profissionais.\n")

def excluir_profissional() -> None:
    print("\n🗑️  Excluir Profissional")
    try:
        pid = int(input_nao_vazio("ID do profissional: "))
        idx = next((i for i, p in enumerate(db["profissionais"]) if p["id"] == pid), None)
        if idx is None:
            raise LookupError("Profissional não encontrado.")

        if any(c["id_profissional"] == pid for c in db["consultas"]):
            raise ValueError("Profissional possui consultas relacionadas. Exclua/ajuste as consultas primeiro.")

        db["profissionais"].pop(idx)
    except Exception as e:
        print(f"❌ Erro ao excluir profissional: {e}")
    else:
        print("✅ Profissional excluído!")
    finally:
        print("↩️  Retornando ao menu de profissionais.\n")
