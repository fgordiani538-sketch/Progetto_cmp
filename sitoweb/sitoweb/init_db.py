import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("didattica.db")

con = sqlite3.connect(DB_PATH)
cur = con.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS prodotti (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nome TEXT NOT NULL,
  prezzo REAL NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
)
""")

# Inserisce dati di esempio SOLO se la tabella è vuota
count = cur.execute("SELECT COUNT(*) FROM prodotti").fetchone()[0]
if count == 0:
    cur.executemany(
        "INSERT INTO prodotti (nome, prezzo) VALUES (?, ?)",
        [("Penna", 1.20), ("Quaderno", 2.50), ("Zaino", 39.90), ("Mouse", 12.99)]
    )

con.commit()
con.close()

print(f"DB pronto: {DB_PATH}")