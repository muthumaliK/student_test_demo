"""Task operations for a single session."""
from dataclasses import dataclass


@dataclass
class Task:
    id: int
    title: str
    done: bool = False


class TaskManager:
    def __init__(self):
        self.tasks: list[Task] = []

    def add_task(self, title: str) -> Task:
        task = Task(len(self.tasks) + 1, title.strip())
        self.tasks.append(task)
        return task

    def complete_task(self, task_id: int) -> None:
        selected = next((t for t in self.tasks if t.id == task_id), None)
        if selected is None:
            raise ValueError("Unknown task ID.")
        selected.done = True

    def add_task(self, title: str) -> Task:
        title = title.strip()

        if not title:
            raise ValueError("Task title cannot be empty.")

        if len(title) > 100:
            raise ValueError("Task title cannot exceed 100 characters.")

        task = Task(len(self.tasks) + 1, title)
        self.tasks.append(task)
        return task