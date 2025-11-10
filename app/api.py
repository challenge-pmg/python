import os

from flask import Flask, abort, jsonify, request
from flask_cors import CORS

from app import crud, oracle_crud
from app.models import create_tables

def create_app():
    app = Flask(__name__)
    CORS(app)  # Habilita CORS para desenvolvimento local
    create_tables()

    @app.route("/api/pacientes", methods=["GET"])
    def list_pacientes():
        return jsonify(crud.list_pacientes())

    @app.route("/api/pacientes/<int:pid>", methods=["GET"])
    def get_paciente(pid):
        p = crud.get_paciente(pid)
        if not p:
            abort(404)
        return jsonify(p)

    @app.route("/api/pacientes", methods=["POST"])
    def create_paciente():
        data = request.json or {}
        try:
            nome = data["nome"]
            idade_raw = data.get("idade")
            idade = int(idade_raw) if str(idade_raw).isdigit() else None
            cidade = data.get("cidade")
            telefone = data.get("telefone")
        except Exception as e:
            return jsonify({"error": "Dados invalidos", "detail": str(e)}), 400

        new_id = crud.create_paciente(nome, idade, cidade, telefone)
        return jsonify({"id": new_id}), 201

    @app.route("/api/pacientes/<int:pid>", methods=["PUT"])
    def update_paciente(pid):
        data = request.json or {}
        try:
            nome = data["nome"]
            idade_raw = data.get("idade")
            idade = int(idade_raw) if str(idade_raw).isdigit() else None
            cidade = data.get("cidade")
            telefone = data.get("telefone")
        except Exception as e:
            return jsonify({"error":"Dados invalidos","detail":str(e)}),400
        rows = crud.update_paciente(pid, nome, idade, cidade, telefone)
        if rows == 0:
            abort(404)
        return jsonify({"updated": rows})

    @app.route("/api/pacientes/<int:pid>", methods=["DELETE"])
    def delete_paciente(pid):
        rows = crud.delete_paciente(pid)
        if rows == 0:
            abort(404)
        return jsonify({"deleted": rows})

    # health-check simples
    @app.route("/api/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok", "env": os.getenv("FLASK_ENV", "production")})
    
     # ---------- NOVAS ROTAS ORACLE ----------
    @app.route("/api/oracle/usuarios", methods=["GET"])
    def get_usuarios():
        try:
            return jsonify(oracle_crud.list_usuarios())
        except Exception as exc:
            return jsonify({"error": str(exc)}), 500

    @app.route("/api/oracle/consultas", methods=["GET"])
    def get_consultas():
        try:
            return jsonify(oracle_crud.list_consultas_publicas())
        except Exception as exc:
            return jsonify({"error": str(exc)}), 500

    @app.route("/api/oracle/feedback", methods=["POST"])
    def post_feedback():
        data = request.json or {}
        try:
            id_consulta = int(data["id_consulta"])
            nota = int(data["nota"])
            comentario = data.get("comentario", "")
            oracle_crud.add_feedback(id_consulta, nota, comentario)
            return jsonify({"message": "Feedback registrado com sucesso"}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    return app

if __name__ == "__main__":
    app = create_app()
    # roda em 5001 por padrao para nao conflitar com 5000
    app.run(host="0.0.0.0", port=5001, debug=True)
