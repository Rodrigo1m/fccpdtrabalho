from flask import Flask, jsonify
import os
import requests

app = Flask(__name__)

USERS_API_URL = os.getenv("USERS_API_URL", "http://users-service:5000/api/usuarios")

@app.route("/")
def status():
    return jsonify({"mensagem": "Serviço de relatórios online", "fonte_usuarios": USERS_API_URL})

@app.route("/api/relatorio")
def relatorio_usuarios():
    try:
        resp = requests.get(USERS_API_URL, timeout=5)
        resp.raise_for_status()
        usuarios = resp.json()
    except Exception as e:
        return jsonify({"erro": "Falha ao consultar serviço de usuários", "detalhes": str(e)}), 500

    frases = []
    for u in usuarios:
        nome = u.get("nome", "Desconhecido")
        data = u.get("data_registro", "data não informada")
        status = u.get("status", "indefinido")
        frase = f"Usuário {nome} está ativo desde {data} (status: {status})."
        frases.append(frase)

    return jsonify({
        "origem": "service-b (report-service)",
        "quantidade": len(frases),
        "relatorio": frases
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
