# src/main.py

from src.services.todo_service import TodoService
from src.cli.commands import add_task_command, list_tasks_command, update_task_command, delete_task_command, mark_task_status_command, quit_application_command

def main():
    todo_service = TodoService()
    print("--------------------------------")
    print("Welcome to the Todo CLI App!")
    print("--------------------------------")

    while True:
        print("\nMenu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Status")
        print("6. Quit")

        choice = input("Enter your choice in numbers: ")

        if choice == '1':
            title = input("Enter task title: ")
            description = input("Enter task description (optional): ")
            add_task_command(todo_service, title, description)
        elif choice == '2':
            list_tasks_command(todo_service)
        elif choice == '3':
            try:
                task_id = int(input("Enter task ID to update: "))
                new_title = input(f"Enter new title for task {task_id} (leave empty to keep current): ")
                new_description = input(f"Enter new description for task {task_id} (leave empty to keep current): ")

                # Pass None for empty strings to indicate no change
                title_to_pass = new_title if new_title else None
                description_to_pass = new_description if new_description else None

                update_task_command(todo_service, task_id, title_to_pass, description_to_pass)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter task ID to delete: "))
                delete_task_command(todo_service, task_id)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '5':
            try:
                task_id = int(input("Enter task ID to mark status: "))
                new_status = input("Enter new status (pending/complete): ").lower()
                mark_task_status_command(todo_service, task_id, new_status)
            except ValueError:
                print("Invalid task ID. Please enter a number.")
        elif choice == '6':
            quit_application_command()
            break
        else:
            print("Invalid choice. Please try again.")



if __name__ == "__main__":
    main()
