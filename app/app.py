import os
from flask import Flask, jsonify
import psycopg2

app = Flask(__name__)

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "apppassword")
DB_PORT = int(os.getenv("DB_PORT", "5432"))

def get_conn():
    return psycopg2.connect(
        host=DB_HOST,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        port=DB_PORT,
    )

@app.get("/")
def root():
    return "hello-world\n"

@app.get("/db")
def db_check():
    conn = get_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("CREATE TABLE IF NOT EXISTS hits (n bigint NOT NULL);")
            cur.execute("INSERT INTO hits (n) VALUES (1);")
            cur.execute("SELECT COUNT(*) FROM hits;")
            count = cur.fetchone()[0]
        conn.commit()
        return jsonify({"postgres": "ok", "hits_rows": count})
    finally:
        conn.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

