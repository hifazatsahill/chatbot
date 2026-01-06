"""In-memory storage manager for tasks."""
from typing import Dict, List, Optional
from task_model import Task


class TaskStore:
    """In-memory storage manager for tasks with O(1) ID lookup."""

    def __init__(self):
        """Initialize empty task storage with auto-incrementing ID counter."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def _generate_id(self) -> int:
        """Generate next unique task ID."""
        task_id = self._next_id
        self._next_id += 1
        return task_id

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task and return it."""
        from datetime import datetime

        task_id = self._generate_id()
        task = Task(
            id=task_id,
            title=title,
            description=description,
            status="pending"
        )
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get task by ID. Returns None if not found."""
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update task title and/or description. Returns True if updated."""
        task = self._tasks.get(task_id)
        if not task:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID. Returns True if deleted."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Mark task as completed. Returns True if marked."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark task as pending. Returns True if marked."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """Return all tasks sorted by creation order (sorted by ID)."""
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def clear_all(self) -> None:
        """Clear all tasks and reset ID counter."""
        self._tasks.clear()
        self._next_id = 1

    def is_empty(self) -> bool:
        """Check if no tasks exist."""
        return len(self._tasks) == 0

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)
