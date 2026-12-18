from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

import app

with TemporaryDirectory() as directory:
    app.DB_MODE = "sqlite"
    app.SQLITE_PATH = Path(directory) / "test.db"
    app.init_db()
    app.init_db()
    conn = sqlite3.connect(app.SQLITE_PATH)
    assert conn.execute("SELECT COUNT(*) FROM `user`").fetchone()[0] == 3
    conn.execute("INSERT INTO `user`(name) VALUES (?)", ("Minh & An",))
    conn.commit()
    conn.close()
    status_codes = []
    body = app.home({}, lambda status, headers: status_codes.append(status))
    assert status_codes == ["200 OK"]
    assert "Minh &amp; An" in body[0].decode("utf-8")
    print("OK: user(id, name) -> SELECT -> HTML")
