# -*- coding: utf-8 -*-
from typing import Optional

def novo_profissional_dict(id_: int, nome: str, email: str, tipo: str,
                           crm: Optional[str], status: str, criado_em: str):
    return {
        "id": id_,
        "nome": nome,
        "email": email,
        "tipo": tipo,
        "crm": crm,
        "status": status,
        "criado_em": criado_em,
        "atualizado_em": None
    }
