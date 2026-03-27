from db import get_connection
from datetime import datetime

def create_project(name, description):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO projects (name, description, created_at)
        VALUES (?, ?, ?)
    """, (name, description, datetime.now().isoformat()))

    conn.commit()
    conn.close()

def get_all_projects():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, name, description, created_at FROM projects")
    rows = cur.fetchall()

    conn.close()
    return rows

def project_has_tasks(project_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT 1 FROM tasks WHERE project_id = ?", (project_id,))
    result = cur.fetchone()

    conn.close()
    return result is not None

def delete_project(project_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM projects WHERE id = ?", (project_id,))

    conn.commit()
    conn.close()