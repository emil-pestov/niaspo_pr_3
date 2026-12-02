import os
import time
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)


def get_db_connection():
    for _ in range(10):
        try:
            return mysql.connector.connect(
                host=os.environ.get("DB_HOST", "mysql"),
                user=os.environ.get("DB_USER", "appuser"),
                password=os.environ.get("DB_PASSWORD", "apppass"),
                database=os.environ.get("DB_NAME", "appdb")
            )
        except mysql.connector.Error:
            time.sleep(2)
    raise RuntimeError("Не удалось подключиться к MySQL")


@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, content, created_at FROM notes ORDER BY id DESC")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify(rows)


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content", "Пустая заметка")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO notes (content) VALUES (%s)", (content,))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return jsonify({"id": new_id, "content": content}), 201


@app.route("/")
def index():
    return "Приложение работает. Используйте GET/POST /notes для работы с MySQL."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
