from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

import app

with TemporaryDirectory() as directory:
    app.DB = Path(directory) / "test.db"
    app.init_db()
    app.init_db()
    conn = sqlite3.connect(app.DB)
    assert conn.execute("SELECT COUNT(*) FROM users").fetchone()[0] == 3
    conn.execute("INSERT INTO users(name) VALUES (?)", ("Minh & An",))
    conn.commit()
    conn.close()
    status_codes = []
    body = app.home({}, lambda status, headers: status_codes.append(status))
    assert status_codes == ["200 OK"]
    assert "Minh &amp; An" in body[0].decode()
    print("OK: SQLite -> SELECT -> HTML")
