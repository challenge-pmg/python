from app.db import get_connection

def list_pacientes():
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM paciente ORDER BY id")
        rows = cur.fetchall()
        return [dict(row) for row in rows]
    finally:
        cur.close()
        conn.close()

def get_paciente(paciente_id):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("SELECT * FROM paciente WHERE id = ?", (paciente_id,))
        row = cur.fetchone()
        return dict(row) if row else None
    finally:
        cur.close()
        conn.close()

def create_paciente(nome, idade, cidade, telefone):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO paciente (nome, idade, cidade, telefone) VALUES (?,?,?,?)",
            (nome, idade, cidade, telefone)
        )
        conn.commit()
        return cur.lastrowid
    finally:
        cur.close()
        conn.close()

def update_paciente(paciente_id, nome, idade, cidade, telefone):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute(
            "UPDATE paciente SET nome=?, idade=?, cidade=?, telefone=? WHERE id=?",
            (nome, idade, cidade, telefone, paciente_id)
        )
        conn.commit()
        return cur.rowcount
    finally:
        cur.close()
        conn.close()

def delete_paciente(paciente_id):
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM paciente WHERE id=?", (paciente_id,))
        conn.commit()
        return cur.rowcount
    finally:
        cur.close()
        conn.close()