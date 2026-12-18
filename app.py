import os
import sqlite3
from contextlib import closing
from html import escape
from pathlib import Path
from wsgiref.simple_server import make_server

TITLE = "Le Huynh Phuc Binh - DH52300120 - De 04 (repo de03) - V1"
DB_MODE = os.getenv("DB_MODE", "sqlite").lower()
SQLITE_PATH = Path(os.getenv("DATA_DIR", "data")) / "users.db"

MYSQL_HOST = os.getenv("MYSQL_HOST", "db")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", "3306"))
MYSQL_USER = os.getenv("MYSQL_USER", "student")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "StudentPass_123")
MYSQL_DATABASE = os.getenv("MYSQL_DATABASE", "oss_de03")


def get_mysql_conn():
    import mysql.connector
    return mysql.connector.connect(
        host=MYSQL_HOST,
        port=MYSQL_PORT,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DATABASE,
    )


def init_db():
    if DB_MODE == "mysql":
        conn = get_mysql_conn()
        try:
            cur = conn.cursor()
            cur.execute(
                "CREATE TABLE IF NOT EXISTS `user` ("
                "id INT AUTO_INCREMENT PRIMARY KEY, "
                "name VARCHAR(150) NOT NULL"
                ") ENGINE=InnoDB DEFAULT CHARSET=utf8mb4"
            )
            cur.execute("SELECT COUNT(*) FROM `user`")
            if cur.fetchone()[0] == 0:
                cur.executemany(
                    "INSERT INTO `user`(name) VALUES (%s)",
                    [("Le Huynh Phuc Binh",), ("DH52300120",), ("Nguyen Van A",)],
                )
            conn.commit()
        finally:
            conn.close()
    else:
        SQLITE_PATH.parent.mkdir(parents=True, exist_ok=True)
        with closing(sqlite3.connect(SQLITE_PATH)) as conn, conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS `user` ("
                "id INTEGER PRIMARY KEY AUTOINCREMENT, "
                "name TEXT NOT NULL)"
            )
            if not conn.execute("SELECT 1 FROM `user` LIMIT 1").fetchone():
                conn.executemany(
                    "INSERT INTO `user`(name) VALUES (?)",
                    [("Le Huynh Phuc Binh",), ("DH52300120",), ("Nguyen Van A",)],
                )


def fetch_users():
    if DB_MODE == "mysql":
        conn = get_mysql_conn()
        try:
            cur = conn.cursor()
            cur.execute("SELECT id, name FROM `user` ORDER BY id")
            return cur.fetchall()
        finally:
            conn.close()
    with closing(sqlite3.connect(SQLITE_PATH)) as conn:
        return conn.execute("SELECT id, name FROM `user` ORDER BY id").fetchall()


def home(environ, start_response):
    users = fetch_users()
    rows = "".join(
        f"<tr><td>{uid}</td><td>{escape(str(name))}</td></tr>"
        for uid, name in users
    )
    page = f"""<!doctype html><html lang="vi"><meta charset="utf-8">
<title>De 04 | repo de03 | DH52300120</title>
<body style="font-family:Segoe UI,sans-serif;max-width:720px;margin:40px auto;padding:0 16px">
<h1>{escape(TITLE)}</h1>
    <h1>Xin chào 123</h1>
<p>Che do DB: <strong>{escape(DB_MODE.upper())}</strong></p>
<h2>Bang user(id, name)</h2>
<table border="1" cellpadding="8" cellspacing="0">
<tr><th>id</th><th>name</th></tr>{rows}</table>
</body></html>"""
    start_response("200 OK", [("Content-Type", "text/html; charset=utf-8")])
    return [page.encode("utf-8")]


if __name__ == "__main__":
    init_db()
    port = int(os.getenv("PORT", "8000"))
    with make_server("0.0.0.0", port, home) as server:
        print(f"Serving on http://0.0.0.0:{port} (DB_MODE={DB_MODE})")
        server.serve_forever()
