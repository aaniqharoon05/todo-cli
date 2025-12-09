# src/models/task.py

from dataclasses import dataclass

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str  # e.g., "pending", "complete"
