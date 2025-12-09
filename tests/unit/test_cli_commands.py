# tests/unit/test_cli_commands.py

import pytest
import sys
from unittest.mock import MagicMock, patch
from src.cli.commands import add_task_command, list_tasks_command, update_task_command, delete_task_command, mark_task_status_command, quit_application_command
from src.models.task import Task

@pytest.fixture
def mock_todo_service():
    service = MagicMock()
    service.tasks = []
    service.next_id = 1

    def mock_add_task(title, description=None, status="pending"):
        if not title:
            raise ValueError("Task title cannot be empty.")
        task = Task(id=service.next_id, title=title, description=description, status=status)
        service.tasks.append(task)
        service.next_id += 1
        return task
    service.add_task.side_effect = mock_add_task

    def mock_list_tasks():
        return service.tasks
    service.list_tasks.side_effect = mock_list_tasks

    def mock_get_task_by_id(task_id):
        return next((task for task in service.tasks if task.id == task_id), None)
    service.get_task_by_id.side_effect = mock_get_task_by_id

    def mock_update_task(task_id, title=None, description=None, status=None):
        task = service.get_task_by_id(task_id)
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
    service.update_task.side_effect = mock_update_task

    def mock_delete_task(task_id):
        initial_len = len(service.tasks)
        service.tasks = [task for task in service.tasks if task.id != task_id]
        return len(service.tasks) < initial_len
    service.delete_task.side_effect = mock_delete_task

    return service


def test_add_task_command_success(mock_todo_service, capsys):
    add_task_command(mock_todo_service, "Test Task", "Description")
    captured = capsys.readouterr()
    assert "Task added: Test Task (ID: 1)" in captured.out
    assert len(mock_todo_service.tasks) == 1

def test_add_task_command_empty_title(mock_todo_service, capsys):
    add_task_command(mock_todo_service, "")
    captured = capsys.readouterr()
    assert "Error: Task title cannot be empty." in captured.out
    assert len(mock_todo_service.tasks) == 0

@patch('builtins.input', side_effect=['Test Task', 'Description']) # Mock input for CLI interaction
def test_list_tasks_command_with_tasks(mock_input, mock_todo_service, capsys):
    mock_todo_service.add_task("Task 1")
    mock_todo_service.add_task("Task 2", status="complete")
    list_tasks_command(mock_todo_service)
    captured = capsys.readouterr()
    assert "Tasks:" in captured.out
    assert "✗ [ID: 1] Task 1 - No description (Status: pending)" in captured.out
    assert "✓ [ID: 2] Task 2 - No description (Status: complete)" in captured.out

def test_list_tasks_command_no_tasks(mock_todo_service, capsys):
    list_tasks_command(mock_todo_service)
    captured = capsys.readouterr()
    assert "No tasks found." in captured.out

def test_update_task_command_success(mock_todo_service, capsys):
    task = mock_todo_service.add_task("Old Title", "Old Description")
    update_task_command(mock_todo_service, task.id, "New Title", "New Description", "complete")
    captured = capsys.readouterr()
    assert f"Task {task.id} updated." in captured.out
    updated_task = mock_todo_service.get_task_by_id(task.id)
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"
    assert updated_task.status == "complete"

def test_update_task_command_not_found(mock_todo_service, capsys):
    update_task_command(mock_todo_service, 99, "New Title")
    captured = capsys.readouterr()
    assert "Task with ID 99 not found." in captured.out

def test_update_task_command_empty_title(mock_todo_service, capsys):
    task = mock_todo_service.add_task("Old Title")
    update_task_command(mock_todo_service, task.id, "")
    captured = capsys.readouterr()
    assert "Error: Task title cannot be empty." in captured.out
    assert mock_todo_service.get_task_by_id(task.id).title == "Old Title"

def test_update_task_command_non_integer_id(mock_todo_service, capsys):
    update_task_command(mock_todo_service, "abc", "New Title")
    captured = capsys.readouterr()
    assert "Error: Task ID must be an integer." in captured.out

def test_delete_task_command_success(mock_todo_service, capsys):
    task = mock_todo_service.add_task("Task to delete")
    delete_task_command(mock_todo_service, task.id)
    captured = capsys.readouterr()
    assert f"Task {task.id} deleted." in captured.out
    assert mock_todo_service.get_task_by_id(task.id) is None

def test_delete_task_command_not_found(mock_todo_service, capsys):
    delete_task_command(mock_todo_service, 99)
    captured = capsys.readouterr()
    assert "Task with ID 99 not found." in captured.out

def test_delete_task_command_non_integer_id(mock_todo_service, capsys):
    delete_task_command(mock_todo_service, "abc")
    captured = capsys.readouterr()
    assert "Error: Task ID must be an integer." in captured.out

def test_mark_task_status_command_success(mock_todo_service, capsys):
    task = mock_todo_service.add_task("Task")
    mark_task_status_command(mock_todo_service, task.id, "complete")
    captured = capsys.readouterr()
    assert f"Task {task.id} marked as complete." in captured.out
    assert mock_todo_service.get_task_by_id(task.id).status == "complete"

def test_mark_task_status_command_invalid_status(mock_todo_service, capsys):
    task = mock_todo_service.add_task("Task")
    mark_task_status_command(mock_todo_service, task.id, "invalid")
    captured = capsys.readouterr()
    assert "Invalid status. Must be 'pending' or 'complete'." in captured.out
    assert mock_todo_service.get_task_by_id(task.id).status == "pending"

def test_mark_task_status_command_not_found(mock_todo_service, capsys):
    mark_task_status_command(mock_todo_service, 99, "complete")
    captured = capsys.readouterr()
    assert "Task with ID 99 not found." in captured.out

def test_mark_task_status_command_non_integer_id(mock_todo_service, capsys):
    mark_task_status_command(mock_todo_service, "abc", "complete")
    captured = capsys.readouterr()
    assert "Error: Task ID must be an integer." in captured.out

@patch('builtins.print')
@patch('sys.exit')
def test_quit_application_command(mock_exit, mock_print, capsys):
    quit_application_command()
    mock_print.assert_called_once_with("Goodbye!")
    mock_exit.assert_called_once_with()
