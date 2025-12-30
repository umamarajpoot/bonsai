# Implementation Plan: Phase-I Todo Application

**Version:** 1.0.0
**Date:** 2025-12-30
**Specification Reference:** specs/phase-1-spec-v1.0.0.md

---

## Overview

This document outlines the implementation approach for the Phase-I Todo Application, following clean architecture principles and the Agentic Development Stack.

---

## Implementation Strategy

### Bottom-Up Approach

We'll build from the inside out, following the dependency rule:
1. **Domain Layer** (no dependencies)
2. **Storage Layer** (depends on domain)
3. **Business Logic Layer** (depends on domain and storage interface)
4. **Interface Layer** (depends on business logic)
5. **Application Entry Point** (wires everything together)

This ensures each layer is testable and working before building on top of it.

---

## Phase 1: Project Structure Setup

### Tasks:
1. Create directory structure
2. Create empty `__init__.py` files for packages
3. Create `pyproject.toml` for UV configuration

### Directory Structure:
```
bonsai/
├── Constitution.md              ✓ Created
├── CLAUDE.md                    ⧖ Pending
├── README.md                    ⧖ Pending
├── IMPLEMENTATION_PLAN.md       ⧖ In Progress
├── specs/
│   └── phase-1-spec-v1.0.0.md  ✓ Created
├── src/
│   ├── __init__.py             ⧖ Pending
│   ├── main.py                 ⧖ Pending
│   ├── domain/
│   │   ├── __init__.py         ⧖ Pending
│   │   └── task.py             ⧖ Pending
│   ├── services/
│   │   ├── __init__.py         ⧖ Pending
│   │   └── todo_service.py     ⧖ Pending
│   ├── storage/
│   │   ├── __init__.py         ⧖ Pending
│   │   ├── repository_interface.py  ⧖ Pending
│   │   └── in_memory_repository.py  ⧖ Pending
│   └── interface/
│       ├── __init__.py         ⧖ Pending
│       └── console.py          ⧖ Pending
└── pyproject.toml              ⧖ Pending
```

### Deliverables:
- Complete directory hierarchy
- All package markers (`__init__.py`)
- UV project configuration

---

## Phase 2: Domain Layer Implementation

### File: `src/domain/task.py`

### Implementation Details:

**Class: Task**
- Attributes: id, title, description, completed, created_at, updated_at
- Constructor with validation
- Methods:
  - `mark_complete()` → sets completed=True, updates updated_at
  - `mark_incomplete()` → sets completed=False, updates updated_at
  - `update_title(new_title: str)` → validates and updates title
  - `update_description(new_description: str)` → validates and updates description
  - `to_dict()` → returns dictionary representation (useful for display)

**Validation Rules:**
- Title: 1-100 characters, non-empty after strip
- Description: 0-500 characters
- ID: positive integer

**Key Design Decisions:**
- Use `datetime.datetime.now()` for timestamps
- Validation in constructor and update methods
- Raise `ValueError` for validation failures with descriptive messages
- Immutable ID (set once in constructor)

### Testing Considerations:
- Valid task creation
- Invalid title (empty, too long)
- Invalid description (too long)
- Status transitions
- Update operations
- Timestamp management

---

## Phase 3: Storage Layer Implementation

### File: `src/storage/repository_interface.py`

**Purpose**: Define abstract interface for task storage

**Interface: TaskRepository (ABC)**
- `add(task: Task) -> Task`
- `get(task_id: int) -> Task | None`
- `get_all() -> list[Task]`
- `update(task: Task) -> Task`
- `delete(task_id: int) -> bool`
- `exists(task_id: int) -> bool`
- `get_next_id() -> int`

### File: `src/storage/in_memory_repository.py`

**Purpose**: Implement in-memory storage using dictionary

**Class: InMemoryTaskRepository(TaskRepository)**
- Private attribute: `_tasks: dict[int, Task]`
- Private attribute: `_next_id: int`
- Implements all interface methods

**Implementation Notes:**
- Use Python `dict` for O(1) lookups
- Track next ID with counter (starts at 1)
- `get_all()` returns list sorted by ID
- `delete()` returns False if task doesn't exist
- Thread-safety not required (single-threaded app)

### Key Design Decisions:
- Dictionary key is task ID
- Sequential ID generation (simple, predictable)
- Return None for non-existent tasks (explicit handling)
- Deep copy not needed (single-threaded, no concurrent access)

---

## Phase 4: Business Logic Layer Implementation

### File: `src/services/todo_service.py`

**Purpose**: Orchestrate business operations, enforce business rules

**Class: TodoService**
- Constructor: `__init__(self, repository: TaskRepository)`
- Dependency injection of repository

**Methods:**

1. **`create_task(title: str, description: str = "") -> Task`**
   - Validate inputs
   - Get next ID from repository
   - Create Task entity
   - Store in repository
   - Return created task

2. **`get_task(task_id: int) -> Task | None`**
   - Retrieve task from repository
   - Return None if not found

3. **`get_all_tasks() -> list[Task]`**
   - Retrieve all tasks from repository
   - Return sorted by ID

4. **`update_task(task_id: int, title: str | None = None, description: str | None = None) -> Task`**
   - Retrieve existing task
   - Raise error if not found
   - Update title if provided
   - Update description if provided
   - Store updated task
   - Return updated task

5. **`delete_task(task_id: int) -> bool`**
   - Check if task exists
   - Delete from repository
   - Return success status

6. **`toggle_task_completion(task_id: int) -> Task`**
   - Retrieve task
   - Raise error if not found
   - Toggle completion status
   - Store updated task
   - Return updated task

**Error Handling:**
- Raise `ValueError` for validation errors
- Raise `KeyError` for non-existent task IDs
- Clear, actionable error messages

**Key Design Decisions:**
- Service layer doesn't know about console/UI
- All business rules enforced here
- Repository injected via constructor (enables testing)
- Exceptions propagate to interface layer for handling

---

## Phase 5: Interface Layer Implementation

### File: `src/interface/console.py`

**Purpose**: Handle all user interaction via console

**Class: ConsoleInterface**
- Constructor: `__init__(self, service: TodoService)`
- Dependency injection of service

**Main Method:**
- `run()` → main application loop

**Menu Methods:**

1. **`display_menu() -> None`**
   - Print menu options
   - Clean, numbered format

2. **`get_menu_choice() -> int`**
   - Prompt user for choice (1-6)
   - Validate input
   - Handle invalid input gracefully
   - Return valid choice

**Feature Methods:**

3. **`handle_add_task() -> None`**
   - Prompt for title
   - Prompt for description
   - Call service.create_task()
   - Display success message
   - Handle errors with user-friendly messages

4. **`handle_view_tasks() -> None`**
   - Call service.get_all_tasks()
   - Format and display tasks
   - Handle empty list
   - Show ID, Status, Title, Description

5. **`handle_update_task() -> None`**
   - Prompt for task ID
   - Display current task details
   - Prompt for new title (Enter to skip)
   - Prompt for new description (Enter to skip)
   - Call service.update_task()
   - Display success message
   - Handle errors

6. **`handle_delete_task() -> None`**
   - Prompt for task ID
   - Display task details
   - Confirm deletion (yes/no)
   - Call service.delete_task()
   - Display success message
   - Handle errors

7. **`handle_toggle_completion() -> None`**
   - Prompt for task ID
   - Call service.toggle_task_completion()
   - Display success message with new status
   - Handle errors

**Helper Methods:**

8. **`get_input(prompt: str, required: bool = True, max_length: int | None = None) -> str`**
   - Generic input handler
   - Validation
   - Whitespace trimming
   - Length checking

9. **`get_int_input(prompt: str) -> int`**
   - Get integer input
   - Handle non-numeric input
   - Re-prompt on error

10. **`confirm(prompt: str) -> bool`**
    - Yes/no confirmation
    - Case-insensitive
    - Return boolean

11. **`display_task(task: Task) -> None`**
    - Format and display single task
    - Include all details
    - Visual status indicator

12. **`display_error(message: str) -> None`**
    - Consistent error formatting
    - Clear visual indicator

13. **`display_success(message: str) -> None`**
    - Consistent success formatting
    - Clear visual indicator

14. **`pause() -> None`**
    - "Press Enter to continue"
    - Allows user to read message

**Display Format Constants:**
```python
STATUS_COMPLETE = "[✓]"
STATUS_INCOMPLETE = "[ ]"
SEPARATOR = "=" * 50
```

**Key Design Decisions:**
- All user interaction happens here
- Service layer exceptions caught and displayed nicely
- Input validation and re-prompting on errors
- Consistent formatting throughout
- Clear visual feedback for all actions

---

## Phase 6: Application Entry Point

### File: `src/main.py`

**Purpose**: Wire up all components and start application

**Structure:**
```python
from domain.task import Task
from storage.in_memory_repository import InMemoryTaskRepository
from services.todo_service import TodoService
from interface.console import ConsoleInterface

def main() -> None:
    """Application entry point."""
    # Initialize storage
    repository = InMemoryTaskRepository()

    # Initialize service
    service = TodoService(repository)

    # Initialize interface
    console = ConsoleInterface(service)

    # Run application
    try:
        console.run()
    except KeyboardInterrupt:
        print("\n\nApplication terminated by user.")
    except Exception as e:
        print(f"\n\nUnexpected error: {e}")
        print("Application will now exit.")

if __name__ == "__main__":
    main()
```

**Key Design Decisions:**
- Dependency injection chain
- Top-level error handling
- Graceful shutdown on Ctrl+C
- Clean separation of concerns

---

## Phase 7: Project Configuration

### File: `pyproject.toml`

**Purpose**: Configure UV package manager and project metadata

**Contents:**
```toml
[project]
name = "todo-app"
version = "1.0.0"
description = "Phase-I: In-Memory Todo Console Application"
requires-python = ">=3.13"
dependencies = []

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.uv]
dev-dependencies = []
```

**Key Design Decisions:**
- No external dependencies (standard library only)
- Python 3.13+ requirement
- Ready for future dev dependencies (tests, linting)

---

## Phase 8: Documentation

### File: `README.md`

**Purpose**: User-facing setup and usage instructions

**Sections:**
1. Project Overview
2. Features
3. Requirements
4. Installation
5. Usage
6. Project Structure
7. Development
8. Future Phases

**Key Content:**
- Quick start guide (< 5 minutes)
- Clear installation steps using UV
- Usage examples with screenshots
- Menu navigation
- Troubleshooting

### File: `CLAUDE.md`

**Purpose**: Instructions for AI assistants working on this project

**Sections:**
1. Project Context
2. Development Rules
3. Architecture Overview
4. Making Changes
5. Common Tasks
6. Quality Standards
7. References

**Key Content:**
- Reference to Constitution
- Spec-driven development process
- Architecture principles
- How to add features
- How to fix bugs
- Code style guidelines

---

## Implementation Order Summary

1. ✓ Constitution.md
2. ✓ Specifications
3. ⧗ Implementation Plan (this document)
4. Project structure setup
5. Domain layer (`task.py`)
6. Storage interface (`repository_interface.py`)
7. Storage implementation (`in_memory_repository.py`)
8. Business logic (`todo_service.py`)
9. Console interface (`console.py`)
10. Main entry point (`main.py`)
11. Project configuration (`pyproject.toml`)
12. README.md
13. CLAUDE.md

---

## Testing Strategy

### Manual Testing Checklist

After implementation, test these scenarios:

**Basic Operations:**
- [ ] Add task with title only
- [ ] Add task with title and description
- [ ] View empty task list
- [ ] View task list with multiple tasks
- [ ] Update task title only
- [ ] Update task description only
- [ ] Update both title and description
- [ ] Delete task with confirmation
- [ ] Cancel task deletion
- [ ] Toggle task to complete
- [ ] Toggle task back to incomplete

**Error Handling:**
- [ ] Enter invalid menu choice
- [ ] Enter non-numeric menu choice
- [ ] Add task with empty title
- [ ] Add task with title too long (>100 chars)
- [ ] Add task with description too long (>500 chars)
- [ ] Update non-existent task
- [ ] Delete non-existent task
- [ ] Toggle completion of non-existent task

**Edge Cases:**
- [ ] Start app with no tasks
- [ ] Add 100+ tasks (performance check)
- [ ] Very long title (at 100 char limit)
- [ ] Very long description (at 500 char limit)
- [ ] Special characters in title/description
- [ ] Press Enter for optional description

**User Experience:**
- [ ] All prompts are clear
- [ ] Error messages are helpful
- [ ] Success messages are displayed
- [ ] Menu is easy to navigate
- [ ] Task display is readable
- [ ] Confirmation works for delete

---

## Risk Assessment

### Low Risk:
- Domain layer implementation (straightforward)
- Storage layer (simple dictionary)
- Business logic (clear requirements)

### Medium Risk:
- Console input validation (many edge cases)
- Error message clarity (must be user-friendly)
- Display formatting (must be readable)

### Mitigation:
- Thorough manual testing
- Clear error messages
- Consistent formatting helpers
- Input validation at multiple layers

---

## Success Criteria

Implementation is complete when:
1. All 5 features working correctly
2. All manual test cases pass
3. Code follows clean architecture
4. All functions have type hints and docstrings
5. Error handling is comprehensive
6. User experience is intuitive
7. README allows setup in < 5 minutes
8. Code matches specifications

---

## Next Steps

After Phase-I completion:
1. Gather user feedback
2. Document lessons learned
3. Plan Phase-II (database persistence)
4. Update architecture diagrams
5. Consider additional features

---

**Plan Status**: Ready for Implementation
**Estimated Complexity**: Medium
**Estimated Files**: 13 files total
**Lines of Code**: ~800-1000 LOC estimated
