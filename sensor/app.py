from flask import Flask, jsonify, request
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

@app.get("/sensores")
def sensores():
    dados = {
        "temperatura": random.randint(20,100),
        "umidade": random.randint(30, 100)
    }

    return jsonify(dados)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)