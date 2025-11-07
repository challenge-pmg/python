import os
from dotenv import load_dotenv
import oracledb

load_dotenv()

# Dados de conexão Oracle
ORACLE_USER = os.getenv("ORACLE_USER", "RM565187")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "220802")
ORACLE_DSN = os.getenv("ORACLE_DSN", "oracle.fiap.com.br:1521/orcl")

def get_connection():
    """Retorna uma conexão ativa com o banco Oracle."""
    conn = oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        dsn=ORACLE_DSN
    )
    return conn