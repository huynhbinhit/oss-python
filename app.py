import os
import sqlite3
from contextlib import closing
from html import escape
from pathlib import Path
from wsgiref.simple_server import make_server

TITLE = "Le Huynh Phuc Binh - DH52300120 - V1"
DB = Path(os.getenv("DATA_DIR", "data")) / "users.db"


def init_db():
    DB.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(DB)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS users "
                     "(id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
        if not conn.execute("SELECT 1 FROM users LIMIT 1").fetchone():
            conn.executemany("INSERT INTO users(name) VALUES (?)",
                             [("Phuc Binh",), ("An",), ("Bình",)])


def home(environ, start_response):
    with closing(sqlite3.connect(DB)) as conn:
        users = conn.execute("SELECT id, name FROM users ORDER BY id").fetchall()
    rows = "".join(f"<tr><td>{uid}</td><td>{escape(name)}</td></tr>"
                   for uid, name in users)
    page = f"""<!doctype html><html lang="vi"><meta charset="utf-8">
    <title>OSS | Users</title><h1>{escape(TITLE)}</h1>
    <h2>Danh sách users</h2><table border="1" cellpadding="8">
    <tr><th>id</th><th>name</th></tr>{rows}</table></html>"""
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
    return [page.encode("utf-8")]


if __name__ == "__main__":
    init_db()
    port = int(os.getenv("PORT", "8000"))
    with make_server("0.0.0.0", port, home) as server:
        server.serve_forever()
