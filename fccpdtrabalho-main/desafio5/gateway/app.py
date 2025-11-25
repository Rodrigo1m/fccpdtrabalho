from flask import Flask, jsonify
import requests

app = Flask(__name__)

USERS_SERVICE_URL = "http://service-users:5001/users"
ORDERS_SERVICE_URL = "http://service-orders:5002/orders"

@app.route("/users")
def proxy_users():
    response = requests.get(USERS_SERVICE_URL)
    return jsonify(response.json())

@app.route("/orders")
def proxy_orders():
    response = requests.get(ORDERS_SERVICE_URL)
    return jsonify(response.json())

@app.route("/")
def home():
    return {"message": "API Gateway funcionando! Endpoints: /users e /orders"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
