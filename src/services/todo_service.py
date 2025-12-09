# src/services/todo_service.py

from typing import List, Optional
from src.models.task import Task

class TodoService:
    def __init__(self):
        self.tasks: List[Task] = []
        self.next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        if not title:
            raise ValueError("Task title cannot be empty.")
        task = Task(id=self.next_id, title=title, description=description, status="pending")
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        return next((task for task in self.tasks if task.id == task_id), None)

    def list_tasks(self) -> List[Task]:
        return self.tasks

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None, status: Optional[str] = None) -> Optional[Task]:
        task = self.get_task_by_id(task_id)
        if task:
            if title is not None:
                if not title:
                    raise ValueError("Task title cannot be empty.")
                task.title = title
            if description is not None:
                task.description = description
            if status is not None:
                if status not in ["pending", "complete"]:
                    raise ValueError("Status must be 'pending' or 'complete'.")
                task.status = status
            return task
        return None

    def delete_task(self, task_id: int) -> bool:
        initial_len = len(self.tasks)
        self.tasks = [task for task in self.tasks if task.id != task_id]
        return len(self.tasks) < initial_len
