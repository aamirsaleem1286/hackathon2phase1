"""
Task model representing a single todo item in the system (Domain Model component per SP.PLAN).
"""

class Task:
    """
    Represents a single todo item in the system (Domain Model component per SP.PLAN).
    """

    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initializes a new Task instance.

        Args:
            id (int): Unique identifier for the task (auto-generated sequential integer starting from 1 in service)
            title (str): Required title of the task (1-200 characters)
            description (str): Optional description of the task (max 1000 characters)
            completed (bool): Completion status (defaults to False)

        Raises:
            ValueError: If title is empty or exceeds length limits
        """
        if not title or len(title) == 0:
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError(f"Title exceeds maximum length of 200 characters: {len(title)} characters provided")
        if len(description) > 1000:
            raise ValueError(f"Description exceeds maximum length of 1000 characters: {len(description)} characters provided")

        self.id = id
        self.title = title
        self.description = description
        self.completed = completed

    def __repr__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.title}"