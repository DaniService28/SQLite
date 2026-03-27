from projects import (
    create_project, 
    get_all_projects,
    delete_project,
    project_has_tasks
)
from tasks import ( 
    create_task, 
    get_all_tasks, 
    get_tasks_by_project, 
    mark_task_completed, 
    delete_task
)
from time_logs import log_time, get_all_time_logs
from utils import (
    get_int_input,
    get_optional_date,
    project_exists,
    task_exists,
    print_projects,
    print_tasks,
    print_time_logs,
    print_total_time_report,
    print_tasks_due_soon,
    print_overdue_tasks,
    print_tasks_by_project,
    print_task_completed
)
from reports import (
    get_total_time_per_project,
    get_tasks_due_soon,
    get_overdue_tasks
)


def show_menu():
    print("\n   Project Tracker Menu: ")
    print("1. Create project")
    print("2. List all projects")
    print("3. Create task")
    print("4. List all tasks")
    print("5. Log time")
    print("6. List all time logs")
    print("7. Total time per project")
    print("8. Tasks due soon")
    print("9. Overdue tasks")
    print("10. List tasks by project")
    print("11. Mark task as completed")
    print("12. Delete task")
    print("13. Delete project")
    print("0. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Project name: ")
            description = input("Project description: ")
            create_project(name, description)
            print("Project created successfully!")

        elif choice == "2":
            projects = get_all_projects()
            print_projects(projects)


        elif choice == "3":
            project_id = get_int_input("Project ID: ")

            if not project_exists(project_id):
                print("Project does not exist. Please enter a valid project ID.")
                continue

            title = input("Task title: ")
            due_date = get_optional_date("Due date (YYYY-MM-DD) or leave empty: ")

            create_task(project_id, title, due_date)
            print("Task created successfully!")


        elif choice == "4":
            tasks = get_all_tasks()
            print_tasks(tasks)

        elif choice == "5":
            task_id = get_int_input("Task ID: ")

            if not task_exists(task_id):
                print("Task does not exist. Please enter a valid task ID.")
                continue

            minutes = get_int_input("Minutes worked: ")
            log_time(task_id, minutes)
            print("Time logged successfully!")

        elif choice == "6":
            logs = get_all_time_logs()
            print_time_logs(logs)

        elif choice == "7":
            rows = get_total_time_per_project()
            print_total_time_report(rows)

        elif choice == "8":
            rows = get_tasks_due_soon()
            print_tasks_due_soon(rows)

        elif choice == "9":
            rows = get_overdue_tasks()
            print_overdue_tasks(rows)

        elif choice == "10":
            project_id = get_int_input("Project ID: ")

            if not project_exists(project_id):
                print("Project does not exist. Please enter a valid project ID.")
                continue

            tasks = get_tasks_by_project(project_id)
            print_tasks_by_project(tasks, project_id)
            
        elif choice == "11":
            task_id = get_int_input("Task ID: ")

            if not task_exists(task_id):
                print("Task does not exist. Please enter a valid task ID.")
                continue

            mark_task_completed(task_id)
            print_task_completed(task_id)
        
        elif choice == "12":
            task_id = get_int_input("Task ID: ")

            if not task_exists(task_id):
                print("Task does not exist. Please enter a valid task ID.")
                continue

            delete_task(task_id)
            print(f"Task {task_id} deleted successfully.")
        
        elif choice == "13":
            project_id = get_int_input("Project ID: ")

            if not project_exists(project_id):
                print("Project does not exist. Please enter a valid project ID.")
                continue

            if project_has_tasks(project_id):
                print("Cannot delete project. It still has tasks assigned.")
                continue

            delete_project(project_id)
            print(f"Project {project_id} deleted successfully.")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()