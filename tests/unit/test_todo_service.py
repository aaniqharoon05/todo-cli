# tests/unit/test_todo_service.py

import pytest
from src.services.todo_service import TodoService
from src.models.task import Task

def test_add_task():
    service = TodoService()
    task = service.add_task("Test Task", "Description for test task")
    assert isinstance(task, Task)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Description for test task"
    assert task.status == "pending"
    assert len(service.tasks) == 1

def test_add_task_no_description():
    service = TodoService()
    task = service.add_task("Another Task")
    assert task.id == 1
    assert task.title == "Another Task"
    assert task.description is None
    assert task.status == "pending"

def test_add_task_empty_title():
    service = TodoService()
    with pytest.raises(ValueError, match="Task title cannot be empty."):
        service.add_task("")

def test_list_tasks_empty():
    service = TodoService()
    tasks = service.list_tasks()
    assert len(tasks) == 0

def test_list_tasks_multiple():
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")
    tasks = service.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"

def test_get_task_by_id_found():
    service = TodoService()
    task1 = service.add_task("Task 1")
    task2 = service.add_task("Task 2")
    found_task = service.get_task_by_id(task1.id)
    assert found_task == task1

def test_get_task_by_id_not_found():
    service = TodoService()
    service.add_task("Task 1")
    found_task = service.get_task_by_id(99)
    assert found_task is None

def test_update_task_title():
    service = TodoService()
    task = service.add_task("Old Title")
    updated_task = service.update_task(task.id, title="New Title")
    assert updated_task.title == "New Title"
    assert service.get_task_by_id(task.id).title == "New Title"

def test_update_task_description():
    service = TodoService()
    task = service.add_task("Task", "Old Description")
    updated_task = service.update_task(task.id, description="New Description")
    assert updated_task.description == "New Description"
    assert service.get_task_by_id(task.id).description == "New Description"

def test_update_task_status():
    service = TodoService()
    task = service.add_task("Task")
    updated_task = service.update_task(task.id, status="complete")
    assert updated_task.status == "complete"
    assert service.get_task_by_id(task.id).status == "complete"

def test_update_task_invalid_status():
    service = TodoService()
    task = service.add_task("Task")
    with pytest.raises(ValueError, match="Status must be 'pending' or 'complete'."):
        service.update_task(task.id, status="invalid")

def test_update_task_not_found():
    service = TodoService()
    updated_task = service.update_task(99, title="New Title")
    assert updated_task is None

def test_delete_task_success():
    service = TodoService()
    task = service.add_task("Task to delete")
    assert service.delete_task(task.id) is True
    assert service.get_task_by_id(task.id) is None

def test_delete_task_not_found():
    service = TodoService()
    service.add_task("Task 1")
    assert service.delete_task(99) is False
    assert len(service.tasks) == 1
