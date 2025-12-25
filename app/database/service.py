import sqlite3
from datetime import datetime

DB = "/home/ubuntu/pc-diagnostic-data/service.db"

def save_service(serial, customer, bill):
    conn = sqlite3.connect(DB)
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS service_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            serial TEXT,
            customer TEXT,
            bill TEXT,
            date TEXT
        )
    """)

    c.execute("""
        INSERT INTO service_history (serial, customer, bill, date)
        VALUES (?,?,?,?)
    """, (serial, customer, bill, datetime.now().strftime("%Y-%m-%d %H:%M")))

    conn.commit()
    conn.close()
