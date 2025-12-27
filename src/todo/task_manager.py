from typing import List
from .task import Task

class TaskManager:
    """Manages all task operations."""

    def __init__(self):
        self._tasks: List[Task] = []
        self._last_id = 0

    def add_task(self, title: str, description: str) -> Task:
        """Creates and adds a new task."""
        self._last_id += 1
        task = Task(
            task_id=self._last_id,
            title=title,
            description=description,
        )
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        """Returns all tasks."""
        return self._tasks

    def find_task_by_id(self, task_id: int) -> Task | None:
        """Finds a task by its ID."""
        for task in self._tasks:
            if task.task_id == task_id:
                return task
        return None

    def toggle_task_status(self, task_id: int) -> Task | None:
        """Toggles the status of a task."""
        task = self.find_task_by_id(task_id)
        if task:
            if task.status == "Incomplete":
                task.status = "Complete"
            else:
                task.status = "Incomplete"
        return task

    def update_task(self, task_id: int, title: str, description: str) -> Task | None:
        """Updates a task's title and description."""
        task = self.find_task_by_id(task_id)
        if task:
            task.title = title
            task.description = description
        return task

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        task = self.find_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False
