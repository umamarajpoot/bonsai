"""In-memory repository implementation using dictionary."""

from src.domain.task import Task
from src.storage.repository_interface import TaskRepository


class InMemoryTaskRepository(TaskRepository):
    """In-memory implementation of TaskRepository using Python dictionary.

    This implementation stores tasks in memory using a dictionary for O(1) lookups.
    Data is lost when the application exits (non-persistent).

    Suitable for Phase-I development and testing. Can be easily replaced with
    database implementation in future phases.

    Attributes:
        _tasks: Dictionary mapping task IDs to Task objects
        _next_id: Counter for generating sequential task IDs
    """

    def __init__(self) -> None:
        """Initialize empty repository with ID counter starting at 1."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, task: Task) -> Task:
        """Store a new task in the dictionary.

        Args:
            task: Task entity to store

        Returns:
            The stored task (same instance)

        Raises:
            ValueError: If task with same ID already exists
        """
        if task.id in self._tasks:
            raise ValueError(f"Task with ID {task.id} already exists")

        self._tasks[task.id] = task
        return task

    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID from the dictionary.

        Args:
            task_id: Unique identifier of the task

        Returns:
            Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks sorted by ID.

        Returns:
            List of all tasks ordered by ID (creation order)
            Empty list if no tasks exist
        """
        return sorted(self._tasks.values(), key=lambda task: task.id)

    def update(self, task: Task) -> Task:
        """Update an existing task in the dictionary.

        Args:
            task: Task entity with updated values

        Returns:
            The updated task (same instance)

        Raises:
            KeyError: If task does not exist
        """
        if task.id not in self._tasks:
            raise KeyError(f"Task with ID {task.id} not found")

        self._tasks[task.id] = task
        return task

    def delete(self, task_id: int) -> bool:
        """Remove a task from the dictionary.

        Args:
            task_id: Unique identifier of the task to delete

        Returns:
            True if task was deleted, False if task didn't exist
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def exists(self, task_id: int) -> bool:
        """Check if a task exists in the dictionary.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if task exists, False otherwise
        """
        return task_id in self._tasks

    def get_next_id(self) -> int:
        """Generate the next available task ID.

        Returns:
            Next sequential ID (positive integer starting from 1)

        Note:
            IDs are never reused, even after deletion. This ensures
            uniqueness and prevents confusion from reused IDs.
        """
        current_id = self._next_id
        self._next_id += 1
        return current_id
