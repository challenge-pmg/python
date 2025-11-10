from contextlib import closing

from app.db import PRIMARY_DB_VENDOR, get_connection


def create_tables() -> None:
    """
    Cria as tabelas necessarias quando o backend usa SQLite.
    No ambiente Oracle os objetos ja devem existir, entao nada e feito.
    """
    if PRIMARY_DB_VENDOR != "sqlite":
        return

    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS paciente (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER,
                cidade TEXT,
                telefone TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT
            )
            """
        )
        # garante colunas novas quando tabela ja existia
        cur.execute("PRAGMA table_info(paciente)")
        existing = {row[1] for row in cur.fetchall()}
        if "created_at" not in existing:
            cur.execute("ALTER TABLE paciente ADD COLUMN created_at TEXT")
            cur.execute(
                "UPDATE paciente SET created_at = COALESCE(created_at, CURRENT_TIMESTAMP)"
            )
        if "updated_at" not in existing:
            cur.execute("ALTER TABLE paciente ADD COLUMN updated_at TEXT")
        conn.commit()
