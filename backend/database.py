import os
import sqlite3


DB_PATH = 'financials.db'

def init_db():
    if not os.path.exists(DB_PATH):
        print('Database not found... Creating now')
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        conn.close()
    else:
        print('Financials DB already exists!')

def fetch_users():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    sql = """
    select * from Users
    """
    cursor.execute(sql)
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]