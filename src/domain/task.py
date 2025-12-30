"""Task entity - Core domain model for todo items."""

from datetime import datetime


class Task:
    """Represents a todo task with title, description, and completion status.

    A Task is the core entity in the domain model. It encapsulates all business
    rules related to task management, including validation and state transitions.

    Attributes:
        id: Unique identifier for the task (positive integer)
        title: Task title (1-100 characters, required)
        description: Task description (0-500 characters, optional)
        completed: Whether the task is completed (boolean)
        created_at: Timestamp when task was created
        updated_at: Timestamp when task was last modified
    """

    def __init__(
        self,
        task_id: int,
        title: str,
        description: str = "",
        completed: bool = False,
    ) -> None:
        """Initialize a new Task.

        Args:
            task_id: Unique identifier (must be positive integer)
            title: Task title (1-100 characters)
            description: Task description (0-500 characters, optional)
            completed: Initial completion status (defaults to False)

        Raises:
            ValueError: If validation fails for any attribute
        """
        if task_id <= 0:
            raise ValueError("Task ID must be a positive integer")

        self._id = task_id
        self.title = title
        self.description = description
        self.completed = completed
        self.created_at = datetime.now()
        self.updated_at = datetime.now()

    @property
    def id(self) -> int:
        """Get task ID (read-only)."""
        return self._id

    @property
    def title(self) -> str:
        """Get task title."""
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        """Set task title with validation.

        Args:
            value: New title value

        Raises:
            ValueError: If title is invalid (empty, too short, too long)
        """
        if not isinstance(value, str):
            raise ValueError("Title must be a string")

        stripped = value.strip()
        if not stripped:
            raise ValueError("Title cannot be empty")
        if len(stripped) > 100:
            raise ValueError("Title must be 100 characters or less")

        self._title = stripped

    @property
    def description(self) -> str:
        """Get task description."""
        return self._description

    @description.setter
    def description(self, value: str) -> None:
        """Set task description with validation.

        Args:
            value: New description value

        Raises:
            ValueError: If description is too long
        """
        if not isinstance(value, str):
            raise ValueError("Description must be a string")

        stripped = value.strip()
        if len(stripped) > 500:
            raise ValueError("Description must be 500 characters or less")

        self._description = stripped

    def mark_complete(self) -> None:
        """Mark task as completed and update timestamp."""
        self.completed = True
        self.updated_at = datetime.now()

    def mark_incomplete(self) -> None:
        """Mark task as incomplete and update timestamp."""
        self.completed = False
        self.updated_at = datetime.now()

    def update_title(self, new_title: str) -> None:
        """Update task title with validation.

        Args:
            new_title: New title value

        Raises:
            ValueError: If new title is invalid
        """
        self.title = new_title
        self.updated_at = datetime.now()

    def update_description(self, new_description: str) -> None:
        """Update task description with validation.

        Args:
            new_description: New description value

        Raises:
            ValueError: If new description is invalid
        """
        self.description = new_description
        self.updated_at = datetime.now()

    def to_dict(self) -> dict:
        """Convert task to dictionary representation.

        Returns:
            Dictionary with all task attributes

        Useful for serialization, display, and testing.
        """
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def __repr__(self) -> str:
        """Return string representation for debugging."""
        status = "✓" if self.completed else " "
        return f"Task({self.id}, [{status}] {self.title})"

    def __str__(self) -> str:
        """Return user-friendly string representation."""
        status = "✓" if self.completed else " "
        return f"[{status}] {self.title}"
