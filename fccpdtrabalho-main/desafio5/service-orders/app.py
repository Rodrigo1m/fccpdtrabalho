from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/orders")
def get_orders():
    orders = [
        {"id": 101, "user_id": 1, "product": "Notebook"},
        {"id": 102, "user_id": 2, "product": "Headset"}
    ]
    return jsonify(orders)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
