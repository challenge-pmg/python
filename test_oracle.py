from app.db import get_connection

try:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT table_name FROM user_tables")
    for row in cur.fetchall():
        print(row[0])
    print("Conexão Oracle funcionando! ✅")
except Exception as e:
    print("Erro:", e)
finally:
    cur.close()
    conn.close()