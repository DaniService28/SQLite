from db import get_connection
from datetime import datetime

def log_time(task_id, minutes):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO time_logs (task_id, minutes, log_date)
        VALUES (?, ?, ?)
    """, (task_id, minutes, datetime.now().isoformat()))

    conn.commit()
    conn.close()

def get_all_time_logs():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, task_id, minutes, log_date FROM time_logs")
    rows = cur.fetchall()

    conn.close()
    return rows