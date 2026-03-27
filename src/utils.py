from db import get_connection

def project_exists(project_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT 1 FROM projects WHERE id = ?", (project_id,))
    result = cur.fetchone()

    conn.close()
    return result is not None

def task_exists(task_id):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT 1 FROM tasks WHERE id = ?", (task_id,))
    result = cur.fetchone()

    conn.close()
    return result is not None

def get_optional_date(prompt):
    value = input(prompt)
    return value if value.strip() != "" else None

def get_int_input(prompt):
    while True:
        value = input(prompt)
        if value.isdigit():
            return int(value)
        print("Invalid input. Please enter a number.")
        
def print_projects(projects):
    """ A"""
    print("\n  > Projects:    ")
    if not projects:
        print("No projects found.")
        return

    for p in projects:
        project_id, name, description, created_at = p
        print(f"[{project_id}] {name} — {description} (Created: {created_at})")
        
def print_tasks(tasks):
    print("\n  > Tasks:    ")
    if not tasks:
        print("No tasks found.")
        return

    for t in tasks:
        task_id, project_id, title, status, due_date = t
        due = due_date if due_date else "No due date"
        print(f"[{task_id}] {title} — Project {project_id} — {status} — Due: {due}")
        
def print_time_logs(logs):
    print("\n  > Time Logs:   ")
    if not logs:
        print("No logs found.")
        return

    for log in logs:
        log_id, task_id, minutes, log_date = log
        print(f"[{log_id}] Task {task_id} — {minutes} min — {log_date}")
        
def print_total_time_report(rows):
    # Get total time per project, then print in a nice format
    print("\n  > Total Time per Project:   ")
    for row in rows:
        project_id, name, total_minutes = row
        print(f"[{project_id}] {name} — {total_minutes} minutes")
        
def print_tasks_due_soon(rows):
    # Get tasks due soon, then print in a nice format
    print("\n  > Tasks Due Soon (Next 7 Days):   ")
    if not rows:
        print("No upcoming tasks.")
        return

    for row in rows:
        task_id, project_id, title, status, due_date = row
        print(f"[{task_id}] {title} — Project {project_id} — Due: {due_date}")
        
def print_overdue_tasks(rows):
    print("\n  > Overdue Tasks:   ")
    if not rows:
        print("No overdue tasks.")
        return

    for row in rows:
        task_id, project_id, title, status, due_date = row
        print(f"[{task_id}] {title} — Project {project_id} — Due: {due_date}")
        
def print_tasks_by_project(tasks, project_id):
    print(f"\n  > Tasks for Project {project_id} ")
    if not tasks:
        print("No tasks found for this project.")
        return

    for t in tasks:
        task_id, project_id, title, status, due_date = t
        due = due_date if due_date else "No due date"
        print(f"[{task_id}] {title} — {status} — Due: {due}")
        
def print_task_completed(task_id):
    print(f"Task {task_id} marked as completed.")