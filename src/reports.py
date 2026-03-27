from db import get_connection

def get_total_time_per_project():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT p.id, p.name, 
               IFNULL(SUM(tl.minutes), 0) AS total_minutes
        FROM projects p
        LEFT JOIN tasks t ON p.id = t.project_id
        LEFT JOIN time_logs tl ON t.id = tl.task_id
        GROUP BY p.id, p.name
        ORDER BY p.id;
    """)

    rows = cur.fetchall()
    conn.close()
    return rows

def get_tasks_due_soon():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, project_id, title, status, due_date
        FROM tasks
        WHERE due_date IS NOT NULL
        AND DATE(due_date) <= DATE('now', '+7 days')
        AND status = 'pending'
        ORDER BY due_date;
    """)

    rows = cur.fetchall()
    conn.close()
    return rows

def get_overdue_tasks():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT id, project_id, title, status, due_date
        FROM tasks
        WHERE due_date IS NOT NULL
        AND DATE(due_date) < DATE('now')
        AND status = 'pending'
        ORDER BY due_date;
    """)

    rows = cur.fetchall()
    conn.close()
    return rows