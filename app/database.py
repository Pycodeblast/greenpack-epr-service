import sqlite3

conn = sqlite3.connect("greenpack.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS declarations (
    record_id TEXT PRIMARY KEY,
    producer_id TEXT,
    month TEXT,
    declared_quantities TEXT,
    created_at TEXT
)
""")

conn.commit()