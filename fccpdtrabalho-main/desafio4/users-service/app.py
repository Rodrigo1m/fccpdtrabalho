from flask import Flask, jsonify

app = Flask(__name__)

USERS = [
    {"id": 1, "nome": "Julia Farias", "data_registro": "2022-01-15", "status": "ativo"},
    {"id": 2, "nome": "Rafael Moura", "data_registro": "2023-03-02", "status": "inativo"},
    {"id": 3, "nome": "Bianca Souza", "data_registro": "2021-11-30", "status": "ativo"},
]

@app.route("/")
def status():
    return jsonify({"mensagem": "Serviço de usuários online", "total_usuarios": len(USERS)})

@app.route("/api/usuarios")
def listar_usuarios():
    return jsonify(USERS)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
