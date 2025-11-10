from contextlib import closing
from typing import Dict, List, Optional

from app.db import get_connection


def _rows_to_dicts(rows) -> List[Dict]:
    """Converte linhas do banco em dicionarios simples."""
    return [dict(row) for row in rows]


def list_pacientes() -> List[Dict]:
    """Retorna todos os pacientes ordenados por ID."""
    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            """
            SELECT id, nome, idade, cidade, telefone, created_at, updated_at
            FROM paciente
            ORDER BY id
            """
        )
        return _rows_to_dicts(cur.fetchall())


def get_paciente(paciente_id: int) -> Optional[Dict]:
    """Busca um paciente pelo ID."""
    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            """
            SELECT id, nome, idade, cidade, telefone, created_at, updated_at
            FROM paciente
            WHERE id = ?
            """,
            (paciente_id,),
        )
        row = cur.fetchone()
        return dict(row) if row else None


def create_paciente(
    nome: str, idade: Optional[int], cidade: Optional[str], telefone: Optional[str]
) -> int:
    """Insere um novo paciente e retorna o ID criado."""
    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            """
            INSERT INTO paciente (nome, idade, cidade, telefone, created_at)
            VALUES (?,?,?, ?, CURRENT_TIMESTAMP)
            """,
            (nome, idade, cidade, telefone),
        )
        conn.commit()
        return cur.lastrowid


def update_paciente(
    paciente_id: int,
    nome: str,
    idade: Optional[int],
    cidade: Optional[str],
    telefone: Optional[str],
) -> int:
    """Atualiza os dados de um paciente e retorna o numero de linhas afetadas."""
    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            """
            UPDATE paciente
            SET nome = ?,
                idade = ?,
                cidade = ?,
                telefone = ?,
                updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            (nome, idade, cidade, telefone, paciente_id),
        )
        conn.commit()
        return cur.rowcount


def delete_paciente(paciente_id: int) -> int:
    """Remove um paciente definitivamente."""
    with closing(get_connection()) as conn, closing(conn.cursor()) as cur:
        cur.execute("DELETE FROM paciente WHERE id = ?", (paciente_id,))
        conn.commit()
        return cur.rowcount
