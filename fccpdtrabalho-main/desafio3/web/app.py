from flask import Flask, jsonify
import os
import psycopg2
import redis

app = Flask(__name__)

# Variáveis do Compose
DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_NAME = os.getenv("DB_NAME")
REDIS_HOST = os.getenv("REDIS_HOST")

# Conexões
cache = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

def get_db_conn():
    return psycopg2.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASS,
        dbname=DB_NAME
    )

@app.route("/")
def home():
    return jsonify({"msg": "API do Desafio 3 funcionando!"})

@app.route("/produtos")
def produtos():
    # Teste Redis cache → se existir, retorna mais rápido
    cached = cache.get("lista_produtos")
    if cached:
        return jsonify({"from": "redis-cache", "data": cached})

    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute("SELECT nome, preco FROM produtos;")
    rows = cur.fetchall()
    conn.close()

    # Salva em cache por 30s
    cache.setex("lista_produtos", 30, str(rows))

    return jsonify({"from": "database", "data": rows})

@app.route("/ping-redis")
def ping_redis():
    cache.set("ping", "pong")
    return jsonify({"redis": cache.get("ping")})

@app.route("/ping-db")
def ping_db():
    conn = get_db_conn()
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM produtos;")
    count = cur.fetchone()[0]
    conn.close()
    return jsonify({"total_produtos": count})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
