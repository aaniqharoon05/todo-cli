# src/cli/commands.py

import sys
from typing import Optional
from src.services.todo_service import TodoService

def add_task_command(todo_service: TodoService, title: str, description: Optional[str] = None):
    try:
        task = todo_service.add_task(title, description)
        print(f"Task added: {task.title} (ID: {task.id})")
    except ValueError as e:
        print(f"Error: {e}")

def list_tasks_command(todo_service: TodoService):
    tasks = todo_service.list_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        print("\nTasks:")
        for task in tasks:
            status_indicator = "✓" if task.status == "complete" else "✗"
            print(f"{status_indicator} [ID: {task.id}] {task.title} - {task.description if task.description else 'No description'} (Status: {task.status})")

def update_task_command(todo_service: TodoService, task_id: str, title: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None):
    try:
        task_id = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
    try:
        task = todo_service.get_task_by_id(task_id)
        if task:
            update_fields = {}
            if title is not None:
                update_fields["title"] = title
            if description is not None:
                update_fields["description"] = description
            if status is not None:
                update_fields["status"] = status

            if update_fields:
                updated_task = todo_service.update_task(task_id, **update_fields)
                if updated_task:
                    print(f"Task {task_id} updated.")
                else:
                    print(f"Failed to update task {task_id}.")
            else:
                print("No update details provided.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")

def delete_task_command(todo_service: TodoService, task_id: str):
    try:
        task_id = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
    if todo_service.delete_task(task_id):
        print(f"Task {task_id} deleted.")
    else:
        print(f"Task with ID {task_id} not found.")

def mark_task_status_command(todo_service: TodoService, task_id: str, new_status: str):
    try:
        task_id = int(task_id)
    except ValueError:
        print("Error: Task ID must be an integer.")
        return
    try:
        if new_status not in ["pending", "complete"]:
            print("Invalid status. Must be 'pending' or 'complete'.")
            return

        updated_task = todo_service.update_task(task_id, status=new_status)
        if updated_task:
            print(f"Task {task_id} marked as {updated_task.status}.")
        else:
            print(f"Task with ID {task_id} not found.")
    except ValueError as e:
        print(f"Error: {e}")

def quit_application_command():
    print("Goodbye!")
    sys.exit()
