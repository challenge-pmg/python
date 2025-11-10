# -*- coding: utf-8 -*-
from datetime import datetime
from typing import List, Dict, Tuple
from ..db.database import db, proximo_id
from ..utils.validators import input_nao_vazio, parse_datetime

def criar_consulta() -> None:
    print("\n📆 Agendar Consulta")
    try:
        id_paciente = int(input_nao_vazio("ID do paciente: "))
        id_profissional = int(input_nao_vazio("ID do profissional: "))

        if not any(p["id"] == id_paciente for p in db["pacientes"]):
            raise LookupError("Paciente não encontrado.")
        if not any(p["id"] == id_profissional for p in db["profissionais"]):
            raise LookupError("Profissional não encontrado.")

        data_hora_str = input_nao_vazio("Data e hora (dd/mm/aaaa HH:MM): ")
        try:
            dt = parse_datetime(data_hora_str)
        except ValueError:
            raise ValueError("Data/hora inválidas. Formato esperado: dd/mm/aaaa HH:MM.")

        tipo = input_nao_vazio("Tipo (PRESENCIAL/TELECONSULTA): ").upper()
        if tipo not in {"PRESENCIAL", "TELECONSULTA"}:
            raise ValueError("Tipo inválido.")
        link = None
        if tipo == "TELECONSULTA":
            link = input_nao_vazio("Link de acesso: ")

        status = "AGENDADA"

        novo = {
            "id": proximo_id(db["consultas"]),
            "id_paciente": id_paciente,
            "id_profissional": id_profissional,
            "data_hora": dt.strftime("%d/%m/%Y %H:%M"),
            "tipo": tipo,
            "link": link,
            "status": status,
            "criado_em": datetime.now().isoformat(timespec="seconds"),
            "atualizado_em": None
        }
        if (tipo == "TELECONSULTA" and not link) or (tipo == "PRESENCIAL" and link):
            raise ValueError("Regra de link violada (teleconsulta exige link; presencial não pode ter link).")

        db["consultas"].append(novo)
    except Exception as e:
        print(f"❌ Erro ao agendar consulta: {e}")
    else:
        print("✅ Consulta agendada com sucesso!")
    finally:
        print("↩️  Retornando ao menu de consultas.\n")

def listar_consultas() -> None:
    print("\n📋 Lista de Consultas")
    if not db["consultas"]:
        print("(vazio)\n"); return
    for c in db["consultas"]:
        print(f"ID {c['id']:>3} | Pac {c['id_paciente']:>3} | Prof {c['id_profissional']:>3} | "
              f"{c['data_hora']} | {c['tipo']} | {c['status']}")
    print()

def atualizar_consulta() -> None:
    print("\n✏️  Atualizar Consulta")
    try:
        cid = int(input_nao_vazio("ID da consulta: "))
        cons = next((c for c in db["consultas"] if c["id"] == cid), None)
        if not cons:
            raise LookupError("Consulta não encontrada.")

        print("Deixe vazio para manter o valor atual.")
        tipo = input(f"Tipo (PRESENCIAL/TELECONSULTA) [{cons['tipo']}]: ").strip().upper() or cons["tipo"]
        data_hora = input(f"Data/hora (dd/mm/aaaa HH:MM) [{cons['data_hora']}]: ").strip() or cons["data_hora"]
        link = input(f"Link (somente se TELECONSULTA) [{cons.get('link') or ''}]: ").strip() or cons.get("link")
        status = input(f"Status (AGENDADA/REALIZADA/CANCELADA/FALTOU) [{cons['status']}]: ").strip().upper() or cons["status"]

        if tipo not in {"PRESENCIAL", "TELECONSULTA"}:
            raise ValueError("Tipo inválido.")
        from ..utils.validators import parse_datetime
        try:
            parse_datetime(data_hora)
        except ValueError:
            raise ValueError("Data/hora inválidas.")

        if status not in {"AGENDADA", "REALIZADA", "CANCELADA", "FALTOU"}:
            raise ValueError("Status inválido.")

        if (tipo == "TELECONSULTA" and not link) or (tipo == "PRESENCIAL" and link):
            raise ValueError("Regra de link violada (teleconsulta exige link; presencial não pode ter link).")

        cons["tipo"] = tipo
        cons["data_hora"] = data_hora
        cons["link"] = link
        cons["status"] = status
        cons["atualizado_em"] = datetime.now().isoformat(timespec="seconds")
    except Exception as e:
        print(f"❌ Erro ao atualizar consulta: {e}")
    else:
        print("✅ Consulta atualizada!")
    finally:
        print("↩️  Retornando ao menu de consultas.\n")

def excluir_consulta() -> None:
    print("\n🗑️  Excluir Consulta")
    try:
        cid = int(input_nao_vazio("ID da consulta: "))
        idx = next((i for i, c in enumerate(db["consultas"]) if c["id"] == cid), None)
        if idx is None:
            raise LookupError("Consulta não encontrado.")
        db["consultas"].pop(idx)
    except Exception as e:
        print(f"❌ Erro ao excluir consulta: {e}")
    else:
        print("✅ Consulta excluída!")
    finally:
        print("↩️  Retornando ao menu de consultas.\n")

# Relatórios / estruturas pedidas
def consultas_por_status(status: str) -> List[Dict]:
    return [c for c in db["consultas"] if c["status"].upper() == status.upper()]

def consultas_em_tuplas() -> List[Tuple[int, int, int, str]]:
    return [(c["id"], c["id_paciente"], c["id_profissional"], c["data_hora"]) for c in db["consultas"]]

def consultas_matriz() -> list[list[str]]:
    header = ["ID", "PACIENTE", "PROFISSIONAL", "DATA/HORA", "TIPO", "STATUS"]
    linhas = [[
        str(c["id"]), str(c["id_paciente"]), str(c["id_profissional"]),
        c["data_hora"], c["tipo"], c["status"]
    ] for c in db["consultas"]]
    return [header] + linhas

def imprimir_matriz(matriz: list[list[str]]) -> None:
    col_widths = [max(len(str(item)) for item in col) for col in zip(*matriz)]
    for i, linha in enumerate(matriz):
        ajustada = " | ".join(str(item).ljust(col_widths[idx]) for idx, item in enumerate(linha))
        print(ajustada)
        if i == 0:
            print("-" * len(ajustada))
