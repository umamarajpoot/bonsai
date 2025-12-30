"""Console interface - CLI for user interaction."""

from src.services.todo_service import TodoService
from src.domain.task import Task


class ConsoleInterface:
    """Console-based user interface for the Todo application.

    This class handles all user interaction through the command line interface.
    It translates user input into service calls and formats output for display.

    Display Constants:
        STATUS_COMPLETE: Visual indicator for completed tasks [✓]
        STATUS_INCOMPLETE: Visual indicator for incomplete tasks [ ]
        SEPARATOR: Visual separator line
    """

    STATUS_COMPLETE = "[✓]"
    STATUS_INCOMPLETE = "[ ]"
    SEPARATOR = "=" * 60

    def __init__(self, service: TodoService) -> None:
        """Initialize console interface with service dependency.

        Args:
            service: TodoService instance for business operations
        """
        self._service = service

    def run(self) -> None:
        """Main application loop.

        Displays menu, gets user choice, and routes to appropriate handler.
        Continues until user chooses to exit.
        """
        print("\n" + self.SEPARATOR)
        print("Welcome to Todo Application - Phase I")
        print(self.SEPARATOR + "\n")

        while True:
            self.display_menu()
            choice = self.get_menu_choice()

            if choice == 1:
                self.handle_add_task()
            elif choice == 2:
                self.handle_view_tasks()
            elif choice == 3:
                self.handle_update_task()
            elif choice == 4:
                self.handle_delete_task()
            elif choice == 5:
                self.handle_toggle_completion()
            elif choice == 6:
                print("\nThank you for using Todo Application!")
                print("Goodbye!\n")
                break

    def display_menu(self) -> None:
        """Display main menu options."""
        print(self.SEPARATOR)
        print("=== TODO APPLICATION ===")
        print(self.SEPARATOR)
        print("\n1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print()

    def get_menu_choice(self) -> int:
        """Get and validate menu choice from user.

        Returns:
            Valid menu choice (1-6)

        Continues prompting until valid input received.
        """
        while True:
            try:
                choice = int(input("Enter your choice (1-6): ").strip())
                if 1 <= choice <= 6:
                    return choice
                else:
                    print("✗ Error: Please enter a number between 1 and 6\n")
            except ValueError:
                print("✗ Error: Please enter a valid number\n")

    def handle_add_task(self) -> None:
        """Handle add task operation.

        Prompts for title and description, creates task via service,
        and displays success message or error.
        """
        print("\n" + self.SEPARATOR)
        print("=== ADD NEW TASK ===")
        print(self.SEPARATOR + "\n")

        try:
            title = self.get_input(
                "Enter task title (1-100 characters): ",
                required=True,
                max_length=100,
            )

            description = self.get_input(
                "Enter task description (optional, max 500 characters): ",
                required=False,
                max_length=500,
            )

            task = self._service.create_task(title, description)
            self.display_success(f"Task #{task.id} created successfully!")
            print(f"\nTitle: {task.title}")
            if task.description:
                print(f"Description: {task.description}")

        except ValueError as e:
            self.display_error(str(e))
        except Exception as e:
            self.display_error(f"Unexpected error: {e}")

        self.pause()

    def handle_view_tasks(self) -> None:
        """Handle view all tasks operation.

        Retrieves all tasks from service and displays them in formatted table.
        Shows empty state message if no tasks exist.
        """
        print("\n" + self.SEPARATOR)
        print("=== YOUR TASKS ===")
        print(self.SEPARATOR + "\n")

        tasks = self._service.get_all_tasks()

        if not tasks:
            print("No tasks found. Add a task to get started!")
        else:
            print(f"{'ID':<5} {'Status':<8} {'Title':<40}")
            print("-" * 60)

            for task in tasks:
                status = self.STATUS_COMPLETE if task.completed else self.STATUS_INCOMPLETE
                title = task.title[:37] + "..." if len(task.title) > 40 else task.title
                print(f"{task.id:<5} {status:<8} {title:<40}")

            print("\n" + "-" * 60)
            print("\nDETAILED DESCRIPTIONS:")
            print("-" * 60 + "\n")

            for task in tasks:
                status = self.STATUS_COMPLETE if task.completed else self.STATUS_INCOMPLETE
                print(f"Task #{task.id} {status}")
                print(f"Title: {task.title}")
                if task.description:
                    print(f"Description: {task.description}")
                else:
                    print("Description: (none)")
                print()

        self.pause()

    def handle_update_task(self) -> None:
        """Handle update task operation.

        Prompts for task ID, displays current values, prompts for new values,
        and updates task via service. Empty input keeps current value.
        """
        print("\n" + self.SEPARATOR)
        print("=== UPDATE TASK ===")
        print(self.SEPARATOR + "\n")

        try:
            task_id = self.get_int_input("Enter task ID to update: ")
            task = self._service.get_task(task_id)

            if task is None:
                raise KeyError(f"Task with ID {task_id} not found")

            print(f"\nCurrent task details:")
            self.display_task(task)

            print("\nEnter new values (press Enter to keep current value):\n")

            new_title_input = input(f"New title (current: {task.title}): ").strip()
            new_title = new_title_input if new_title_input else None

            new_desc_input = input(
                f"New description (current: {task.description or '(none)'}): "
            ).strip()
            new_desc = new_desc_input if new_desc_input else None

            if new_title is None and new_desc is None:
                print("\n✗ No changes made (both fields left empty)")
            else:
                updated_task = self._service.update_task(task_id, new_title, new_desc)
                self.display_success(f"Task #{task_id} updated successfully!")
                print("\nUpdated task:")
                self.display_task(updated_task)

        except KeyError as e:
            self.display_error(str(e))
            print("  Use option 2 to view all tasks")
        except ValueError as e:
            self.display_error(str(e))
        except Exception as e:
            self.display_error(f"Unexpected error: {e}")

        self.pause()

    def handle_delete_task(self) -> None:
        """Handle delete task operation.

        Prompts for task ID, displays task details for confirmation,
        confirms deletion, and deletes task via service.
        """
        print("\n" + self.SEPARATOR)
        print("=== DELETE TASK ===")
        print(self.SEPARATOR + "\n")

        try:
            task_id = self.get_int_input("Enter task ID to delete: ")
            task = self._service.get_task(task_id)

            if task is None:
                raise KeyError(f"Task with ID {task_id} not found")

            print("\nTask to be deleted:")
            self.display_task(task)

            if self.confirm("\n⚠ Delete this task permanently? (yes/no): "):
                if self._service.delete_task(task_id):
                    self.display_success(f"Task #{task_id} deleted successfully!")
                else:
                    self.display_error(f"Failed to delete task #{task_id}")
            else:
                print("\n✓ Deletion cancelled")

        except KeyError as e:
            self.display_error(str(e))
            print("  Use option 2 to view all tasks")
        except Exception as e:
            self.display_error(f"Unexpected error: {e}")

        self.pause()

    def handle_toggle_completion(self) -> None:
        """Handle toggle completion operation.

        Prompts for task ID, toggles completion status via service,
        and displays success message with new status.
        """
        print("\n" + self.SEPARATOR)
        print("=== MARK COMPLETE/INCOMPLETE ===")
        print(self.SEPARATOR + "\n")

        try:
            task_id = self.get_int_input("Enter task ID: ")
            task = self._service.get_task(task_id)

            if task is None:
                raise KeyError(f"Task with ID {task_id} not found")

            print("\nCurrent status:")
            status = self.STATUS_COMPLETE if task.completed else self.STATUS_INCOMPLETE
            print(f"Task #{task.id} {status} {task.title}")

            updated_task = self._service.toggle_task_completion(task_id)
            new_status = "complete" if updated_task.completed else "incomplete"
            status_icon = (
                self.STATUS_COMPLETE if updated_task.completed else self.STATUS_INCOMPLETE
            )

            self.display_success(f"Task #{task_id} marked as {new_status}!")
            print(f"\nNew status: {status_icon} {updated_task.title}")

        except KeyError as e:
            self.display_error(str(e))
            print("  Use option 2 to view all tasks")
        except Exception as e:
            self.display_error(f"Unexpected error: {e}")

        self.pause()

    def get_input(
        self,
        prompt: str,
        required: bool = True,
        max_length: int | None = None,
    ) -> str:
        """Get text input from user with validation.

        Args:
            prompt: Prompt message to display
            required: Whether input is required (cannot be empty)
            max_length: Maximum length constraint (None for no limit)

        Returns:
            Validated user input (stripped of whitespace)

        Continues prompting until valid input received.
        """
        while True:
            value = input(prompt).strip()

            if not value and not required:
                return ""

            if not value and required:
                print("✗ Error: This field is required\n")
                continue

            if max_length and len(value) > max_length:
                print(f"✗ Error: Maximum length is {max_length} characters\n")
                continue

            return value

    def get_int_input(self, prompt: str) -> int:
        """Get integer input from user.

        Args:
            prompt: Prompt message to display

        Returns:
            Valid integer input

        Continues prompting until valid input received.
        """
        while True:
            try:
                value = input(prompt).strip()
                return int(value)
            except ValueError:
                print("✗ Error: Please enter a valid number\n")

    def confirm(self, prompt: str) -> bool:
        """Get yes/no confirmation from user.

        Args:
            prompt: Confirmation prompt message

        Returns:
            True if user confirms (yes/y), False otherwise
        """
        while True:
            response = input(prompt).strip().lower()
            if response in ("yes", "y"):
                return True
            elif response in ("no", "n"):
                return False
            else:
                print("✗ Error: Please enter 'yes' or 'no'\n")

    def display_task(self, task: Task) -> None:
        """Display detailed task information.

        Args:
            task: Task entity to display
        """
        status = self.STATUS_COMPLETE if task.completed else self.STATUS_INCOMPLETE
        print(f"\nTask #{task.id} {status}")
        print(f"Title: {task.title}")
        print(f"Description: {task.description or '(none)'}")
        print(f"Status: {'Completed' if task.completed else 'Incomplete'}")

    def display_error(self, message: str) -> None:
        """Display error message with consistent formatting.

        Args:
            message: Error message to display
        """
        print(f"\n✗ Error: {message}")

    def display_success(self, message: str) -> None:
        """Display success message with consistent formatting.

        Args:
            message: Success message to display
        """
        print(f"\n✓ {message}")

    def pause(self) -> None:
        """Pause and wait for user to press Enter to continue."""
        input("\nPress Enter to continue...")
