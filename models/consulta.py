# -*- coding: utf-8 -*-
from typing import Optional

def nova_consulta_dict(id_: int, id_paciente: int, id_profissional: int, data_hora: str,
                       tipo: str, link: Optional[str], status: str, criado_em: str):
    return {
        "id": id_,
        "id_paciente": id_paciente,
        "id_profissional": id_profissional,
        "data_hora": data_hora,
        "tipo": tipo,
        "link": link,
        "status": status,
        "criado_em": criado_em,
        "atualizado_em": None
    }
