from db import get_connection

def create_task(project_id, title, due_date=None):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO tasks (project_id, title, status, due_date)
        VALUES (?, ?, 'pending', ?)
    """, (project_id, title, due_date))

    conn.commit()
    conn.close()

def get_all_tasks():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT id, project_id, title, status, due_date FROM tasks")
    rows = cur.fetchall()

    conn.close()
    return rows

def get_tasks_by_project(project_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, project_id, title, status, due_date
        FROM tasks
        WHERE project_id = ?
        ORDER BY id;
    """, (project_id,))

    rows = cur.fetchall()
    conn.close()
    return rows

def mark_task_completed(task_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        UPDATE tasks
        SET status = 'completed'
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

    conn.commit()
    conn.close()