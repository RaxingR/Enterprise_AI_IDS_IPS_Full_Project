
import sqlite3
from datetime import datetime

conn = sqlite3.connect("database/ids_logs.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS alerts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ip TEXT,
    timestamp TEXT
)
""")

def insert_alert(ip):
    cursor.execute("INSERT INTO alerts (ip, timestamp) VALUES (?, ?)", (ip, str(datetime.now())))
    conn.commit()
