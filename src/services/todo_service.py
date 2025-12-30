"""Todo service - Business logic and use cases."""

from src.domain.task import Task
from src.storage.repository_interface import TaskRepository


class TodoService:
    """Service layer for todo business operations.

    This class orchestrates business logic and use cases. It sits between
    the interface layer and the domain/storage layers, enforcing business
    rules and coordinating operations.

    Attributes:
        _repository: Storage implementation for task persistence
    """

    def __init__(self, repository: TaskRepository) -> None:
        """Initialize service with repository dependency.

        Args:
            repository: Implementation of TaskRepository interface
        """
        self._repository = repository

    def create_task(self, title: str, description: str = "") -> Task:
        """Create a new task.

        Business logic:
        - Validates title and description (via Task entity)
        - Generates unique sequential ID
        - Stores task with completed=False
        - Returns created task

        Args:
            title: Task title (1-100 characters, required)
            description: Task description (0-500 characters, optional)

        Returns:
            Newly created Task entity

        Raises:
            ValueError: If validation fails (empty title, too long, etc.)
        """
        task_id = self._repository.get_next_id()
        task = Task(
            task_id=task_id,
            title=title,
            description=description,
            completed=False,
        )
        return self._repository.add(task)

    def get_task(self, task_id: int) -> Task | None:
        """Retrieve a task by ID.

        Args:
            task_id: Unique identifier of the task

        Returns:
            Task if found, None otherwise
        """
        return self._repository.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Retrieve all tasks ordered by ID.

        Returns:
            List of all tasks in creation order
            Empty list if no tasks exist
        """
        return self._repository.get_all()

    def update_task(
        self,
        task_id: int,
        title: str | None = None,
        description: str | None = None,
    ) -> Task:
        """Update an existing task's title and/or description.

        Business rules:
        - Task must exist
        - At least one field should be provided (though both None is allowed)
        - None means "keep current value"
        - Validation applied to new values
        - Updates timestamp

        Args:
            task_id: ID of task to update
            title: New title (None to keep current)
            description: New description (None to keep current)

        Returns:
            Updated Task entity

        Raises:
            KeyError: If task with given ID does not exist
            ValueError: If validation fails for new values
        """
        task = self._repository.get(task_id)
        if task is None:
            raise KeyError(f"Task with ID {task_id} not found")

        if title is not None:
            task.update_title(title)

        if description is not None:
            task.update_description(description)

        return self._repository.update(task)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task permanently.

        Business rules:
        - Deletion is permanent (no undo)
        - Returns False if task doesn't exist (idempotent)

        Args:
            task_id: ID of task to delete

        Returns:
            True if task was deleted, False if didn't exist
        """
        return self._repository.delete(task_id)

    def toggle_task_completion(self, task_id: int) -> Task:
        """Toggle task completion status (complete ↔ incomplete).

        Business rules:
        - Task must exist
        - If completed, mark incomplete
        - If incomplete, mark completed
        - Updates timestamp

        Args:
            task_id: ID of task to toggle

        Returns:
            Updated Task entity with new completion status

        Raises:
            KeyError: If task with given ID does not exist
        """
        task = self._repository.get(task_id)
        if task is None:
            raise KeyError(f"Task with ID {task_id} not found")

        if task.completed:
            task.mark_incomplete()
        else:
            task.mark_complete()

        return self._repository.update(task)

    def task_exists(self, task_id: int) -> bool:
        """Check if a task exists.

        Args:
            task_id: ID of task to check

        Returns:
            True if task exists, False otherwise
        """
        return self._repository.exists(task_id)
