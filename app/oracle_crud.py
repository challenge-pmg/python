from contextlib import closing
from typing import Dict, List

from app.db import get_connection


def _oracle_conn():
    return get_connection("oracle")


def _rows_to_dicts(cursor) -> List[Dict]:
    columns = [col[0].lower() for col in cursor.description]
    return [dict(zip(columns, row)) for row in cursor.fetchall()]


def list_usuarios() -> List[Dict]:
    """Lista usuarios do schema Oracle institucional."""
    with closing(_oracle_conn()) as conn, closing(conn.cursor()) as cur:
        cur.execute(
            "SELECT id_usuario, nome, email, role, criado_em FROM T_TDSPW_PGR_USUARIO"
        )
        return _rows_to_dicts(cur)


def create_usuario(nome: str, email: str, senha: str, role: str) -> None:
    """Insere um novo usuario no Oracle."""
    with closing(_oracle_conn()) as conn, closing(conn.cursor()) as cur:
        sql = """INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
                 VALUES (:1, :2, :3, :4)"""
        cur.execute(sql, (nome, email, senha, role))
        conn.commit()


def list_consultas_publicas() -> List[Dict]:
    """Consulta a view VW_CONSULTAS_PUBLICAS."""
    with closing(_oracle_conn()) as conn, closing(conn.cursor()) as cur:
        cur.execute("SELECT * FROM VW_CONSULTAS_PUBLICAS")
        return _rows_to_dicts(cur)


def add_feedback(id_consulta: int, nota: int, comentario: str) -> None:
    """Registra feedbacks de consultas no Oracle."""
    with closing(_oracle_conn()) as conn, closing(conn.cursor()) as cur:
        sql = """INSERT INTO T_TDSPW_PGR_FEEDBACK_CONSULTA (id_consulta, nota, comentario)
                 VALUES (:1, :2, :3)"""
        cur.execute(sql, (id_consulta, nota, comentario))
        conn.commit()
