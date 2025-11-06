# -*- coding: utf-8 -*-
from typing import Optional, Dict

def novo_paciente_dict(id_: int, nome: str, cpf: str, sexo: str, data_nasc: str,
                       email: Optional[str], status: str, criado_em: str):
    return {
        "id": id_,
        "nome": nome,
        "cpf": cpf,
        "sexo": sexo,
        "data_nasc": data_nasc,
        "email": email,
        "status": status,
        "criado_em": criado_em,
        "atualizado_em": None
    }
