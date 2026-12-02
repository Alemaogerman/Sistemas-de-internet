import os
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def conectar_banco():
    try:
        conexao = psycopg2.connect(DATABASE_URL)
        return conexao

    except psycopg2.Error as erro:
        print(f"Erro ao conectar ao banco: {erro}")
        return None
