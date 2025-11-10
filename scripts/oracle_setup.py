"""
Ferramenta utilitaria para executar os arquivos Oracle localizados em database/oracle:
- create_pgr_sprint4.sql
- drop_pgr_sprint4.sql
- carga_dados.sql

Uso:
    python scripts/oracle_setup.py --action create
    python scripts/oracle_setup.py --action drop
    python scripts/oracle_setup.py --action seed
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

from app.db import get_connection

BASE_DIR = Path(__file__).resolve().parents[1]
SQL_DIR = BASE_DIR / "database" / "oracle"
SQL_MAP = {
    "create": SQL_DIR / "create_pgr_sprint4.sql",
    "drop": SQL_DIR / "drop_pgr_sprint4.sql",
    "seed": SQL_DIR / "carga_dados.sql",
}


def _split_statements(raw_sql: str) -> Iterable[str]:
    """Divide arquivo SQL em comandos individuais (ignorando comentários)."""
    cleaned = []
    for line in raw_sql.splitlines():
        stripped = line.strip()
        if stripped.startswith("--") or stripped == "":
            continue
        cleaned.append(line)
    sql_text = "\n".join(cleaned)

    statements = []
    current = []
    in_string = False
    iterator = iter(enumerate(sql_text))
    for idx, char in iterator:
        if char == "'":
            in_string = not in_string
            current.append(char)
            continue
        if char == ";" and not in_string:
            stmt = "".join(current).strip()
            if stmt:
                statements.append(stmt)
            current = []
            continue
        current.append(char)

    tail = "".join(current).strip()
    if tail:
        statements.append(tail)

    return statements


def run_sql(action: str) -> None:
    sql_path = SQL_MAP[action]
    if not sql_path.exists():
        raise FileNotFoundError(f"Arquivo {sql_path} nao encontrado.")

    sql_text = sql_path.read_text(encoding="utf-8")
    statements = _split_statements(sql_text)

    with get_connection("oracle") as conn:
        with conn.cursor() as cur:
            for stmt in statements:
                cur.execute(stmt)
        conn.commit()
    print(f"Acao '{action}' executada com sucesso usando {sql_path.name}.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Executa scripts Oracle da Sprint 4.")
    parser.add_argument(
        "--action",
        choices=("create", "drop", "seed"),
        required=True,
        help="Escolha o script que sera rodado.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_sql(args.action)


if __name__ == "__main__":
    main()
