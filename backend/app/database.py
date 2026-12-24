import sqlite3, json, os
DB = os.getenv("DATABASE_PATH", os.path.join(os.path.dirname(__file__), "..", "data.db"))

def conn():
    c = sqlite3.connect(DB); c.row_factory = sqlite3.Row; return c

def init():
    with conn() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS cart(product_id TEXT PRIMARY KEY, name TEXT, platform TEXT,
          price REAL, quantity INTEGER, product_link TEXT);
        CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, text TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);
        CREATE TABLE IF NOT EXISTS preferences(id INTEGER PRIMARY KEY CHECK(id=1), data TEXT);
        """)
