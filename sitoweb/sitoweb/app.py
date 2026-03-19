from flask import Flask, jsonify, request
import sqlite3
from pathlib import Path

app = Flask(__name__, static_folder="static", static_url_path="")

DB_PATH = Path(__file__).with_name("didattica.db")

def get_conn():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

@app.get("/")
def home():
    # Pagina comoda di partenza: reindirizza alla lista
    return app.send_static_file("select.html")

# 1) LISTA (tutti) + 2) FILTRO (se arriva ?q=...)
@app.get("/api/prodotti")
def get_prodotti():
    q = (request.args.get("q") or "").strip()

    sql = "SELECT id, nome, prezzo, created_at FROM prodotti"
    params = []

    if q != "":
        sql += " WHERE nome LIKE ?"
        params.append(f"%{q}%")

    sql += " ORDER BY id DESC LIMIT 200"

    with get_conn() as con:
        rows = con.execute(sql, params).fetchall()

    return jsonify({"ok": True, "data": [dict(r) for r in rows]})

# 3) DELETE record
@app.delete("/api/prodotti/<int:pid>")
def delete_prodotto(pid: int):
    with get_conn() as con:
        cur = con.execute("DELETE FROM prodotti WHERE id = ?", (pid,))
        if cur.rowcount == 0:
            return jsonify({"ok": False, "error": "ID non trovato"}), 404

    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)