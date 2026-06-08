from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2
import os
import requests
from psycopg2.extras import RealDictCursor
import time

app = Flask(__name__)
CORS(app)

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_NAME = os.getenv("DB_NAME", "sensores_db")
DB_USER = os.getenv("DB_USER", "user_db")
DB_PASSWORD = os.getenv("DB_PASSWORD", "pass_sensor")
DB_PORT = os.getenv("DB_PORT", "5432")

SENSOR_URL = os.getenv("SENSOR_URL", "http://localhost:5001")

historico = []

def conectar():
    """ ABRE UMA CONEXÃO COM POSTGRE """
    return psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
    )
    time.sleep(3)

def iniciar_banco():
    """ INICIA O BANCO CASO NÃO EXISTA """
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        """
            CREATE TABLE IF NOT EXISTS sensores(
                id SERIAL PRIMARY KEY,
                temperatura INT,
                umidade INT,
                data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """
    )

    conexao.commit()
    cursor.close()
    conexao.close()
    

@app.route("/coletar", methods=['POST'])
def coletar():
    """ RECEBE OS DADOS DO /sensores, SALVA NO BANCO E ADICIONA NA LISTA/ARRAY """

    conexao = conectar()
    cursor = conexao.cursor(cursor_factory=RealDictCursor)

    try:
        resposta = requests.get(
            f"{SENSOR_URL}/sensores",
            timeout=5
        )
        dados = resposta.json()
        historico.append(dados)

        cursor.execute(
            """
                INSERT INTO sensores (temperatura, umidade)
                VALUES (%s, %s)
            """,
            (dados["temperatura"], dados["umidade"])
        )
        conexao.commit()

        return jsonify({"mensagem": "dados salvos com sucesso"}), 201
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    finally:
        cursor.close()
        conexao.close()
    
@app.route("/historico", methods=['GET'])
def dados_salvos():
    return jsonify(historico)

if __name__ == '__main__':
    iniciar_banco()
    app.run(host='0.0.0.0', port=5002)
