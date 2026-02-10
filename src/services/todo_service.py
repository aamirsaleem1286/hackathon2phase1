"""
TodoService responsible for task operations (creation, updates, deletion, completion toggling).
"""

from typing import List, Dict
from ..models.task import Task


class TodoService:
    """
    TodoService responsible for task operations.
    Implements business logic for task operations: task creation, updates, deletion, completion toggling
    """

    def __init__(self):
        """Initialize the service with an empty in-memory storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id = 1

    def _generate_next_id(self) -> int:
        """Generate the next sequential ID starting from 1."""
        current_id = self._next_id
        self._next_id += 1
        return current_id

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Creates a new task with the given title and description.

        Args:
            title (str): The task title (required, non-empty, max 200 chars)
            description (str): The task description (optional, max 1000 chars)

        Returns:
            Task: The created task object with auto-generated sequential ID (starting from 1) and default incomplete status

        Raises:
            ValueError: If title is empty or exceeds length limits
        """
        if not title or len(title) == 0:
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError(f"Title exceeds maximum length of 200 characters: {len(title)} characters provided")
        if len(description) > 1000:
            raise ValueError(f"Description exceeds maximum length of 1000 characters: {len(description)} characters provided")

        task_id = self._generate_next_id()
        task = Task(id=task_id, title=title, description=description, completed=False)
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Task:
        """
        Retrieves a task by its ID.

        Args:
            task_id (int): The unique identifier of the task (sequential integer starting from 1)

        Returns:
            Task: The task object corresponding to the ID

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._tasks:
            raise KeyError(f"No task found with ID {task_id}")
        return self._tasks[task_id]

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieves all tasks in the system.

        Returns:
            List[Task]: A list of all task objects, in order of creation
        """
        # Return tasks in order of their ID (which corresponds to creation order)
        return [self._tasks[tid] for tid in sorted(self._tasks.keys())]

    def update_task(self, task_id: int, title: str = None, description: str = None) -> Task:
        """
        Updates the title and/or description of an existing task.

        Args:
            task_id (int): The unique identifier of the task to update (sequential integer)
            title (str, optional): New title for the task (if provided, max 200 chars)
            description (str, optional): New description for the task (if provided, max 1000 chars)

        Returns:
            Task: The updated task object

        Raises:
            KeyError: If no task exists with the given ID
            ValueError: If title exceeds length limits
        """
        if task_id not in self._tasks:
            raise KeyError(f"No task found with ID {task_id}")

        task = self._tasks[task_id]

        # Update title if provided
        if title is not None:
            if len(title) == 0:
                raise ValueError("Title cannot be empty")
            if len(title) > 200:
                raise ValueError(f"Title exceeds maximum length of 200 characters: {len(title)} characters provided")
            task.title = title

        # Update description if provided
        if description is not None:
            if len(description) > 1000:
                raise ValueError(f"Description exceeds maximum length of 1000 characters: {len(description)} characters provided")
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task by its ID.

        Args:
            task_id (int): The unique identifier of the task to delete (sequential integer)

        Returns:
            bool: True if the task was successfully deleted, False otherwise

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._tasks:
            raise KeyError(f"No task found with ID {task_id}")

        del self._tasks[task_id]
        return True

    def mark_task_completed(self, task_id: int, completed: bool = True) -> Task:
        """
        Marks a task as completed or incomplete.

        Args:
            task_id (int): The unique identifier of the task to update (sequential integer)
            completed (bool): Whether the task should be marked as completed (default True)

        Returns:
            Task: The updated task object with new completion status

        Raises:
            KeyError: If no task exists with the given ID
        """
        if task_id not in self._tasks:
            raise KeyError(f"No task found with ID {task_id}")

        task = self._tasks[task_id]
        task.completed = completed
        return task