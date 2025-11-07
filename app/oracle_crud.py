from app.db import get_connection

# 🔹 Listar todos os usuários
def list_usuarios():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id_usuario, nome, email, role, criado_em FROM T_TDSPW_PGR_USUARIO")
    colunas = [col[0].lower() for col in cur.description]
    dados = [dict(zip(colunas, row)) for row in cur.fetchall()]
    cur.close()
    conn.close()
    return dados

# 🔹 Inserir novo usuário
def create_usuario(nome, email, senha, role):
    conn = get_connection()
    cur = conn.cursor()
    sql = """INSERT INTO T_TDSPW_PGR_USUARIO (nome, email, senha, role)
             VALUES (:1, :2, :3, :4)"""
    cur.execute(sql, (nome, email, senha, role))
    conn.commit()
    cur.close()
    conn.close()

# 🔹 Listar consultas públicas (VIEW)
def list_consultas_publicas():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM VW_CONSULTAS_PUBLICAS")
    colunas = [col[0].lower() for col in cur.description]
    dados = [dict(zip(colunas, row)) for row in cur.fetchall()]
    cur.close()
    conn.close()
    return dados

# 🔹 Inserir feedback de consulta
def add_feedback(id_consulta, nota, comentario):
    conn = get_connection()
    cur = conn.cursor()
    sql = """INSERT INTO T_TDSPW_PGR_FEEDBACK_CONSULTA (id_consulta, nota, comentario)
             VALUES (:1, :2, :3)"""
    cur.execute(sql, (id_consulta, nota, comentario))
    conn.commit()
    cur.close()
    conn.close()