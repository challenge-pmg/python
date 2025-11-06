# -*- coding: utf-8 -*-
from __future__ import annotations
from datetime import datetime
from typing import Dict, List

# "Banco de dados" em memória (Sprint 3)
db: Dict[str, List[dict]] = {
    "pacientes": [],
    "profissionais": [],
    "consultas": []
}

def proximo_id(lista: List[dict], id_field: str = "id") -> int:
    return (max((item.get(id_field, 0) for item in lista), default=0) + 1) if lista else 1

def seed_exemplos() -> None:
    """Semeia dados mínimos para demonstração no vídeo."""
    if db["pacientes"] or db["profissionais"] or db["consultas"]:
        return
    db["pacientes"].extend([
        {"id": 1, "nome": "Ana Souza", "cpf": "12345678901", "sexo": "F",
         "data_nasc": "10/02/1985", "email": "ana@exemplo.com", "status": "ATIVO",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
        {"id": 2, "nome": "Bruno Lima", "cpf": "98765432100", "sexo": "M",
         "data_nasc": "25/09/1990", "email": None, "status": "ATIVO",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
    ])
    db["profissionais"].extend([
        {"id": 1, "nome": "Dra. Carla Mendes", "email": "carla@hcfmusp.br",
         "tipo": "MEDICO", "crm": "CRM-SP-12345", "status": "ATIVO",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
        {"id": 2, "nome": "Enf. Diego Rocha", "email": "diego@hcfmusp.br",
         "tipo": "ENFERMEIRO", "crm": None, "status": "ATIVO",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
    ])
    db["consultas"].extend([
        {"id": 1, "id_paciente": 1, "id_profissional": 1,
         "data_hora": "30/09/2025 14:00", "tipo": "TELECONSULTA",
         "link": "https://meet.exemplo/ana", "status": "AGENDADA",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
        {"id": 2, "id_paciente": 2, "id_profissional": 2,
         "data_hora": "02/10/2025 09:30", "tipo": "PRESENCIAL",
         "link": None, "status": "AGENDADA",
         "criado_em": datetime.now().isoformat(timespec="seconds"), "atualizado_em": None},
    ])
