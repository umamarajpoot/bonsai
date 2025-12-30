"""Main application entry point - Todo Application Phase-I."""

import sys
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from src.storage.in_memory_repository import InMemoryTaskRepository
from src.services.todo_service import TodoService
from src.interface.console import ConsoleInterface


def main() -> None:
    """Initialize and run the Todo application.

    This function wires up all components following clean architecture principles:
    1. Creates storage layer (in-memory repository)
    2. Creates business logic layer (todo service)
    3. Creates interface layer (console UI)
    4. Runs the application

    Error handling:
    - KeyboardInterrupt (Ctrl+C): Graceful shutdown
    - Unexpected exceptions: Display error and exit cleanly
    """
    try:
        print("\nInitializing Todo Application...")

        repository = InMemoryTaskRepository()

        service = TodoService(repository)

        console = ConsoleInterface(service)

        console.run()

    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
        print("Your tasks were stored in memory and will not persist.")
        print("Goodbye!\n")
    except Exception as e:
        print(f"\n\n✗ Unexpected error occurred: {e}")
        print("Application will now exit.")
        print("Please report this issue if it persists.\n")


if __name__ == "__main__":
    main()
