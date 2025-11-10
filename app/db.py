import os
import sqlite3
from pathlib import Path
from typing import Literal, Optional

try:
    from dotenv import load_dotenv
except ModuleNotFoundError:  # pragma: no cover - fallback para ambientes sem dependencia
    def load_dotenv(*_, **__):
        return None

load_dotenv()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = Path(os.getenv("DATA_DIR", BASE_DIR / "data"))
DEFAULT_SQLITE_PATH = DATA_DIR / "data.db"
SQLITE_DB_PATH = Path(os.getenv("SQLITE_DB_PATH", DEFAULT_SQLITE_PATH))
SQLITE_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
PRIMARY_DB_VENDOR: Literal["sqlite", "oracle"] = os.getenv("DB_VENDOR", "sqlite").lower()  # pragma: allowlist secret

# Variaveis para Oracle (opcional)
ORACLE_USER = os.getenv("ORACLE_USER", "RM565187")
ORACLE_PASSWORD = os.getenv("ORACLE_PASSWORD", "220802")
ORACLE_DSN = os.getenv("ORACLE_DSN", "oracle.fiap.com.br:1521/orcl")


def _get_sqlite_connection() -> sqlite3.Connection:
    """Abre conexao SQLite e ativa row_factory para dicts."""
    conn = sqlite3.connect(SQLITE_DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _get_oracle_connection():
    """Abre conexao Oracle apenas quando necessario."""
    try:
        import oracledb  # type: ignore
    except ModuleNotFoundError as err:  # pragma: no cover - mensagem amigavel
        raise RuntimeError(
            "O driver oracledb nao esta instalado. "
            "Execute `pip install oracledb` ou ajuste o arquivo .env para usar SQLite."
        ) from err

    return oracledb.connect(
        user=ORACLE_USER,
        password=ORACLE_PASSWORD,
        dsn=ORACLE_DSN,
    )


def get_connection(target_vendor: Optional[str] = None):
    """
    Retorna uma conexao ativa.
    - Por padrao utiliza SQLite (`DB_VENDOR=sqlite`) compartilhando o arquivo data/data.db.
    - Quando `target_vendor='oracle'`, tenta abrir uma conexao Oracle.
    """
    vendor = (target_vendor or PRIMARY_DB_VENDOR).lower()
    if vendor == "oracle":
        return _get_oracle_connection()
    return _get_sqlite_connection()
