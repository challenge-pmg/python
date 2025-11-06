# -*- coding: utf-8 -*-
import re
from datetime import datetime

def input_nao_vazio(prompt: str) -> str:
    while True:
        valor = input(prompt).strip()
        if valor:
            return valor
        print("⚠️  Campo obrigatório. Tente novamente.")

def validar_cpf(cpf: str) -> bool:
    return bool(re.fullmatch(r"\d{11}", cpf))

def validar_email(email: str) -> bool:
    return bool(re.fullmatch(r"[^@]+@[^@]+\.[^@]+", email))

def validar_sexo(sexo: str) -> bool:
    return sexo.upper() in {"M", "F", "O"}

def validar_status_pessoa(status: str) -> bool:
    return status.upper() in {"ATIVO", "INATIVO", "FALECIDO"}

def validar_tipo_profissional(tipo: str) -> bool:
    return tipo.upper() in {"MEDICO", "ENFERMEIRO", "PSICOLOGO", "FISIOTERAPEUTA"}

def validar_data(data_str: str, formato: str = "%d/%m/%Y") -> bool:
    try:
        datetime.strptime(data_str, formato)
        return True
    except ValueError:
        return False

def parse_datetime(datahora: str, formato: str = "%d/%m/%Y %H:%M"):
    return datetime.strptime(datahora, formato)
