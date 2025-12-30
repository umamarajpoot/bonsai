# Todo Application - Phase I

A console-based task management application built with clean architecture principles and spec-driven development.

**Version:** 1.0.0
**Phase:** I - In-Memory Console Application
**Status:** Production Ready

---

## Overview

This is Phase-I of "The Evolution of Todo" project, demonstrating professional software development practices through a simple console-based todo application. Built from the ground up following clean architecture, this application establishes the foundation for future evolution into database-backed, web-based, and AI-powered systems.

### Key Features

- **Add Tasks**: Create tasks with title and description
- **View Tasks**: See all tasks with completion status
- **Update Tasks**: Modify task title or description
- **Delete Tasks**: Remove tasks permanently with confirmation
- **Toggle Completion**: Mark tasks as complete or incomplete
- **In-Memory Storage**: Fast, simple data storage (non-persistent)

### Architecture Highlights

- **Clean Architecture**: Clear separation of domain, business logic, storage, and interface layers
- **Repository Pattern**: Abstract storage behind interface for easy replacement
- **Service Layer**: Centralized business logic and validation
- **Type Safety**: Full type hints throughout codebase
- **Rich Domain Model**: Business rules enforced in entities

---

## Quick Start

Get up and running in less than 5 minutes.

### Prerequisites

- **Python 3.13+** installed
- **UV** package manager (recommended) or pip

### Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd bonsai
   ```

2. **No dependencies to install** (uses Python standard library only)

3. **Run the application**:
   ```bash
   python src/main.py
   ```

That's it! The application will start and display the main menu.

### Alternative: Using UV

If you have UV installed:

```bash
uv run src/main.py
```

---

## Usage Guide

### Main Menu

When you start the application, you'll see:

```
============================================================
=== TODO APPLICATION ===
============================================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

### Adding a Task

1. Select option **1** from the main menu
2. Enter task title (1-100 characters, required)
3. Enter description (0-500 characters, optional - press Enter to skip)
4. Task is created with a unique ID

**Example:**
```
Enter task title: Buy groceries
Enter task description: Milk, eggs, bread, coffee

✓ Task #1 created successfully!

Title: Buy groceries
Description: Milk, eggs, bread, coffee
```

### Viewing All Tasks

Select option **2** to see all your tasks in a formatted table:

```
=== YOUR TASKS ===

ID    Status   Title
------------------------------------------------------------
1     [ ]      Buy groceries
2     [✓]      Finish report
3     [ ]      Call dentist

DETAILED DESCRIPTIONS:
------------------------------------------------------------

Task #1 [ ]
Title: Buy groceries
Description: Milk, eggs, bread, coffee

Task #2 [✓]
Title: Finish report
Description: Q4 financial report for management

Task #3 [ ]
Title: Call dentist
Description: Schedule annual checkup
```

Legend:
- `[ ]` = Incomplete task
- `[✓]` = Completed task

### Updating a Task

1. Select option **3**
2. Enter the task ID
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

**Example:**
```
Enter task ID to update: 1

Current task details:
Task #1 [ ]
Title: Buy groceries
Description: Milk, eggs, bread, coffee

Enter new values (press Enter to keep current value):

New title (current: Buy groceries): Buy groceries and snacks
New description (current: Milk, eggs, bread, coffee): [Enter]

✓ Task #1 updated successfully!
```

### Deleting a Task

1. Select option **4**
2. Enter the task ID
3. Confirm deletion by typing "yes" or "y"

**Example:**
```
Enter task ID to delete: 2

Task to be deleted:
Task #2 [✓]
Title: Finish report
Description: Q4 financial report for management

⚠ Delete this task permanently? (yes/no): yes

✓ Task #2 deleted successfully!
```

### Marking Complete/Incomplete

1. Select option **5**
2. Enter the task ID
3. Status automatically toggles

**Example:**
```
Enter task ID: 1

Current status:
Task #1 [ ] Buy groceries

✓ Task #1 marked as complete!

New status: [✓] Buy groceries
```

### Exiting

Select option **6** to exit the application gracefully.

**Note:** All tasks are stored in memory and will be lost when you exit. This is by design for Phase-I.

---

## Project Structure

```
bonsai/
├── Constitution.md              # Project principles and rules
├── CLAUDE.md                   # AI assistant development guide
├── README.md                   # This file
├── IMPLEMENTATION_PLAN.md      # Detailed implementation plan
├── specs/                      # Specification documents
│   └── phase-1-spec-v1.0.0.md
├── src/                        # Python source code
│   ├── __init__.py
│   ├── main.py                # Application entry point
│   ├── domain/                # Core business entities
│   │   ├── __init__.py
│   │   └── task.py           # Task entity with validation
│   ├── services/              # Business logic layer
│   │   ├── __init__.py
│   │   └── todo_service.py   # Todo use cases
│   ├── storage/               # Data persistence layer
│   │   ├── __init__.py
│   │   ├── repository_interface.py    # Storage contract
│   │   └── in_memory_repository.py    # In-memory implementation
│   └── interface/             # User interaction layer
│       ├── __init__.py
│       └── console.py        # CLI interface
└── pyproject.toml            # UV project configuration
```

### Layer Responsibilities

**Domain Layer** (`domain/`):
- Pure business entities (Task)
- Business rules and validation
- No external dependencies

**Storage Layer** (`storage/`):
- Abstract repository interface
- In-memory implementation
- Easily replaceable with database

**Services Layer** (`services/`):
- Business logic orchestration
- Use case implementations
- Coordinates domain and storage

**Interface Layer** (`interface/`):
- Console-based UI
- User input handling
- Output formatting

---

## Development

### Code Style

- **PEP 8** compliant with 100-character line limit
- **Type hints** on all function signatures
- **Docstrings** on all public functions and classes
- **Clean architecture** with strict layer dependencies

### Making Changes

1. Review `Constitution.md` for project principles
2. Check `specs/phase-1-spec-v1.0.0.md` for requirements
3. Follow the architectural patterns established
4. Maintain type safety and documentation

### Testing

Manual testing checklist in `IMPLEMENTATION_PLAN.md`.

Key scenarios to verify:
- Add task with valid/invalid input
- View empty and populated task lists
- Update task fields
- Delete with confirmation
- Toggle completion status
- Error handling for invalid IDs

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'src'"

**Solution**: Run from project root directory:
```bash
cd bonsai
python src/main.py
```

### "ValueError: Title cannot be empty"

**Cause**: Empty or whitespace-only title
**Solution**: Enter a title with at least one non-whitespace character

### "ValueError: Title must be 100 characters or less"

**Cause**: Title exceeds maximum length
**Solution**: Shorten your title to 100 characters or less

### "KeyError: Task with ID X not found"

**Cause**: Task doesn't exist or was deleted
**Solution**: Use option 2 to view all tasks and their IDs

### Application exits unexpectedly

**Cause**: Unhandled error
**Solution**: Check error message and report issue if it persists

---

## Technical Details

### Requirements

- **Python Version**: 3.13 or higher
- **Dependencies**: None (standard library only)
- **Platform**: Windows, macOS, Linux
- **RAM**: Minimal (< 10 MB)

### Limitations

- **No Persistence**: Data lost when application exits
- **Single User**: Not designed for concurrent users
- **In-Memory Only**: Limited by available RAM
- **No Undo**: Deletions are permanent

These limitations are intentional for Phase-I and will be addressed in future phases.

---

## Future Phases

This application is designed to evolve through multiple phases:

### Phase-II: Persistence & Configuration
- SQLite database storage
- Configuration file support
- Data import/export

### Phase-III: Web API
- RESTful API
- Authentication & authorization
- Multi-user support

### Phase-IV: Cloud-Native
- Docker containerization
- Cloud deployment
- Horizontal scalability

### Phase-V: AI Integration
- Natural language task creation
- Smart categorization
- Predictive completion

---

## Documentation

- **Constitution.md**: Project principles, architecture rules, development standards
- **IMPLEMENTATION_PLAN.md**: Detailed implementation approach and testing strategy
- **specs/phase-1-spec-v1.0.0.md**: Complete functional and technical specifications
- **CLAUDE.md**: Guidelines for AI assistants working on this project

---

## Contributing

This project follows spec-driven development:

1. All features must be specified before implementation
2. Code must follow clean architecture principles
3. Changes must maintain backward compatibility or update specs
4. Type hints and documentation required

See `Constitution.md` and `CLAUDE.md` for detailed guidelines.

---

## License

This is a demonstration project for educational purposes.

---

## Acknowledgments

Built with:
- **Clean Architecture** principles by Robert C. Martin
- **Domain-Driven Design** patterns by Eric Evans
- **Spec-Driven Development** methodology
- **Python 3.13+** standard library

---

## Contact & Support

For issues, questions, or suggestions:
1. Review documentation in `specs/` directory
2. Check `IMPLEMENTATION_PLAN.md` for implementation details
3. Consult `Constitution.md` for architectural decisions

---

**Version:** 1.0.0
**Last Updated:** 2025-12-30
**Status:** Production Ready
**Next Phase:** Phase-II (Persistence)
