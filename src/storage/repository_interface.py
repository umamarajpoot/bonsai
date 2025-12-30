"""Repository interface - Abstract storage contract."""

from abc import ABC, abstractmethod
from src.domain.task import Task


class TaskRepository(ABC):
    """Abstract interface for task storage operations.

    This interface defines the contract that all task repository implementations
    must follow. It enables dependency inversion and allows easy swapping of
    storage mechanisms (in-memory, database, file, etc.).

    Following the Repository pattern from Domain-Driven Design.
    """

    @abstractmethod
    def add(self, task: Task) -> Task:
        """Store a new task.

        Args:
            task: Task entity to store

        Returns:
            The stored task (same instance)

        Raises:
            ValueError: If task with same ID already exists
        """
        pass

    @abstractmethod
    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            Task if found, None otherwise
        """
        pass

    @abstractmethod
    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks, ordered by ID (creation order)
            Empty list if no tasks exist
        """
        pass

    @abstractmethod
    def update(self, task: Task) -> Task:
        """Update an existing task.

        Args:
            task: Task entity with updated values

        Returns:
            The updated task (same instance)

        Raises:
            KeyError: If task does not exist
        """
        pass

    @abstractmethod
    def delete(self, task_id: int) -> bool:
        """Remove a task from storage.

        Args:
            task_id: Unique identifier of the task to delete

        Returns:
            True if task was deleted, False if task didn't exist
        """
        pass

    @abstractmethod
    def exists(self, task_id: int) -> bool:
        """Check if a task exists.

        Args:
            task_id: Unique identifier of the task

        Returns:
            True if task exists, False otherwise
        """
        pass

    @abstractmethod
    def get_next_id(self) -> int:
        """Generate the next available task ID.

        Returns:
            Next sequential ID (positive integer)
        """
        pass
