from flask import Flask, jsonify
import os
import psycopg2

app = Flask(__name__)


def get_connection():
    return psycopg2.connect(
        host=os.getenv("POSTGRES_HOST", "postgres"),
        database=os.getenv("POSTGRES_DB", "voting"),
        user=os.getenv("POSTGRES_USER", "voting"),
        password=os.getenv("POSTGRES_PASSWORD", "votingpass")
    )


@app.route("/")
def results():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT choice, COUNT(*) FROM votes GROUP BY choice"
    )

    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify([
        {"choice": choice, "votes": count}
        for choice, count in rows
    ])


@app.route("/health")
def health():
    return {"status": "healthy"}


app.run(host="0.0.0.0", port=5001)
