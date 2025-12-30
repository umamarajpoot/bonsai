# Phase-I Specification: In-Memory Todo Console Application

**Version:** 1.0.0
**Date:** 2025-12-30
**Status:** Active
**Phase:** Phase-I (Console + In-Memory)

---

## Document Control

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0.0 | 2025-12-30 | System | Initial specification |

---

## 1. Purpose

This specification defines the functional and technical requirements for Phase-I of the Todo Evolution project: a console-based task management application with in-memory storage.

### 1.1 Goals
- Establish clean architecture foundation for future phases
- Demonstrate separation of concerns across layers
- Provide full CRUD functionality for task management
- Create intuitive console-based user interface

### 1.2 Non-Goals (Out of Scope)
- Data persistence beyond application lifetime
- Web or GUI interface
- Multi-user support or authentication
- Advanced features (priorities, categories, due dates, search)
- File import/export

---

## 2. System Architecture

### 2.1 Architectural Style
Clean Architecture with layered design:
- **Domain Layer**: Core business entities
- **Business Logic Layer**: Use cases and services
- **Storage Layer**: Data persistence (in-memory)
- **Interface Layer**: User interaction (console)

### 2.2 Layer Dependencies
```
Interface Layer (console.py)
    ↓
Business Logic Layer (todo_service.py)
    ↓
Domain Layer (task.py) ← Storage Layer (in_memory_repository.py)
```

### 2.3 Technology Stack
- **Language**: Python 3.13+
- **Package Manager**: UV
- **Storage**: In-memory (Python dictionary)
- **Interface**: Console (stdin/stdout)

---

## 3. Domain Model

### 3.1 Task Entity

**Purpose**: Represents a single todo item with its attributes and behavior.

**Attributes**:
| Attribute | Type | Required | Constraints | Default |
|-----------|------|----------|-------------|---------|
| id | int | Yes | Unique, positive integer | Auto-assigned |
| title | str | Yes | 1-100 characters | None |
| description | str | No | 0-500 characters | Empty string |
| completed | bool | Yes | True or False | False |
| created_at | datetime | Yes | ISO 8601 format | Current time |
| updated_at | datetime | Yes | ISO 8601 format | Current time |

**Invariants**:
- ID must be unique across all tasks
- Title cannot be empty or whitespace only
- completed defaults to False
- updated_at must be >= created_at

**Methods**:
- `mark_complete()`: Set completed to True, update updated_at
- `mark_incomplete()`: Set completed to False, update updated_at
- `update_title(new_title: str)`: Update title with validation, update updated_at
- `update_description(new_description: str)`: Update description with validation, update updated_at

---

## 4. Functional Requirements

### FR-1: Add Task

**Priority**: Must Have
**Description**: User can create a new task with title and description.

**Acceptance Criteria**:
- AC-1.1: System prompts user for task title
- AC-1.2: System prompts user for task description (optional)
- AC-1.3: System validates title is 1-100 characters
- AC-1.4: System validates description is 0-500 characters
- AC-1.5: System assigns unique sequential ID starting from 1
- AC-1.6: Task is created with completed=False
- AC-1.7: System displays success message with task ID
- AC-1.8: Invalid input shows clear error message and allows retry

**Business Rules**:
- BR-1.1: Title is mandatory and cannot be empty/whitespace
- BR-1.2: Description is optional
- BR-1.3: IDs are sequential integers starting from 1
- BR-1.4: Created tasks are immediately available for viewing

**Error Cases**:
- E-1.1: Title too short (< 1 char): "Error: Title cannot be empty"
- E-1.2: Title too long (> 100 char): "Error: Title must be 100 characters or less"
- E-1.3: Description too long (> 500 char): "Error: Description must be 500 characters or less"

---

### FR-2: View All Tasks

**Priority**: Must Have
**Description**: User can view list of all tasks with their details.

**Acceptance Criteria**:
- AC-2.1: System displays all tasks in table format
- AC-2.2: Display includes: ID, Title, Status, Description
- AC-2.3: Completed tasks clearly distinguished from incomplete
- AC-2.4: Tasks ordered by ID (creation order)
- AC-2.5: Empty state shows message: "No tasks found. Add a task to get started!"
- AC-2.6: Status shown as "[✓]" for completed, "[ ]" for incomplete
- AC-2.7: Long descriptions are not truncated

**Business Rules**:
- BR-2.1: All tasks visible regardless of status
- BR-2.2: Display format is consistent and readable
- BR-2.3: Zero tasks is valid state

**Display Format**:
```
=== Your Tasks ===

ID | Status | Title
-- | ------ | -----
1  | [ ]    | Buy groceries
2  | [✓]    | Finish report
3  | [ ]    | Call dentist

Description for Task 1:
Buy milk, eggs, bread

Description for Task 2:
Q4 financial report for management

Description for Task 3:
Schedule annual checkup
```

---

### FR-3: Update Task

**Priority**: Must Have
**Description**: User can update task title and/or description by ID.

**Acceptance Criteria**:
- AC-3.1: System prompts user for task ID
- AC-3.2: System displays current task details
- AC-3.3: User can update title only
- AC-3.4: User can update description only
- AC-3.5: User can update both title and description
- AC-3.6: User can skip fields to leave unchanged (press Enter)
- AC-3.7: System validates new values using same rules as Add Task
- AC-3.8: System updates updated_at timestamp
- AC-3.9: System displays success message with updated details
- AC-3.10: Invalid task ID shows error: "Error: Task with ID {id} not found"

**Business Rules**:
- BR-3.1: At least one field must be updated
- BR-3.2: Empty input (Enter) means "keep current value"
- BR-3.3: Validation rules same as FR-1
- BR-3.4: completed status not changed by update operation

**User Flow**:
1. User selects "Update Task"
2. System prompts: "Enter task ID:"
3. User enters ID
4. System shows current task details
5. System prompts: "New title (Enter to keep current):"
6. User enters new title or presses Enter
7. System prompts: "New description (Enter to keep current):"
8. User enters new description or presses Enter
9. System updates task and shows success message

---

### FR-4: Delete Task

**Priority**: Must Have
**Description**: User can permanently delete a task by ID.

**Acceptance Criteria**:
- AC-4.1: System prompts user for task ID
- AC-4.2: System displays task details for confirmation
- AC-4.3: System prompts for confirmation: "Delete this task? (yes/no):"
- AC-4.4: Task deleted only if user confirms with "yes" or "y" (case-insensitive)
- AC-4.5: Operation cancelled if user enters "no" or "n"
- AC-4.6: System displays success message: "Task {id} deleted successfully"
- AC-4.7: Deleted task no longer appears in view
- AC-4.8: Invalid task ID shows error: "Error: Task with ID {id} not found"

**Business Rules**:
- BR-4.1: Deletion is permanent and immediate
- BR-4.2: Confirmation required (no undo)
- BR-4.3: Deleted IDs are not reused
- BR-4.4: Deletion removes task from storage completely

**Safety Considerations**:
- Confirmation step prevents accidental deletion
- User must explicitly type "yes" (not just "y" alone is fine)
- Clear messaging about permanent nature

---

### FR-5: Mark Complete/Incomplete

**Priority**: Must Have
**Description**: User can toggle task completion status by ID.

**Acceptance Criteria**:
- AC-5.1: System prompts user for task ID
- AC-5.2: System displays current task status
- AC-5.3: User can mark incomplete task as complete
- AC-5.4: User can mark complete task as incomplete
- AC-5.5: System updates updated_at timestamp
- AC-5.6: System displays success message with new status
- AC-5.7: Invalid task ID shows error: "Error: Task with ID {id} not found"
- AC-5.8: Status change reflected immediately in view

**Business Rules**:
- BR-5.1: Toggle operation (complete ↔ incomplete)
- BR-5.2: No separate "Mark Complete" and "Mark Incomplete" commands
- BR-5.3: Status persists across all operations

---

## 5. Non-Functional Requirements

### NFR-1: Usability
- NFR-1.1: Menu options numbered and clearly labeled
- NFR-1.2: User input prompts are descriptive
- NFR-1.3: Error messages explain what went wrong and how to fix it
- NFR-1.4: Application responds within 100ms for all operations
- NFR-1.5: Clear visual separation between sections

### NFR-2: Reliability
- NFR-2.1: No unhandled exceptions crash the application
- NFR-2.2: Invalid input handled gracefully
- NFR-2.3: Application can handle 1000+ tasks without performance degradation
- NFR-2.4: Data consistency maintained across all operations

### NFR-3: Maintainability
- NFR-3.1: Functions are small (< 50 lines)
- NFR-3.2: Each module has single clear responsibility
- NFR-3.3: Type hints on all function signatures
- NFR-3.4: Docstrings on all public functions and classes
- NFR-3.5: No code duplication (DRY principle)

### NFR-4: Evolvability
- NFR-4.1: Storage interface allows easy database implementation
- NFR-4.2: Business logic independent of console interface
- NFR-4.3: New commands can be added without modifying existing code
- NFR-4.4: Domain model can be extended with new fields

---

## 6. User Interface Specification

### 6.1 Main Menu

```
=== Todo Application ===

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete/Incomplete
6. Exit

Enter your choice (1-6):
```

### 6.2 User Interaction Patterns

**Pattern 1: Input with Validation**
```
Enter task title: [user input]
[If valid] → Continue
[If invalid] → Show error → Prompt again
```

**Pattern 2: Confirmation**
```
[Show details]
Are you sure? (yes/no): [user input]
[If yes] → Execute action
[If no] → Cancel and return to menu
```

**Pattern 3: Success Feedback**
```
✓ Task {id} {action} successfully!
[Press Enter to continue]
```

**Pattern 4: Error Feedback**
```
✗ Error: {error message}
[Press Enter to continue]
```

### 6.3 Input Validation

All user inputs validated before processing:
- Numeric inputs: Must be valid integers
- Text inputs: Length constraints enforced
- Choice inputs: Must be within valid range
- Whitespace: Trimmed from start and end

---

## 7. Data Storage Specification

### 7.1 In-Memory Repository

**Implementation**: Python dictionary
**Key**: Task ID (int)
**Value**: Task object

**Interface Methods**:
- `add(task: Task) -> Task`: Store new task
- `get(task_id: int) -> Task | None`: Retrieve task by ID
- `get_all() -> list[Task]`: Retrieve all tasks
- `update(task: Task) -> Task`: Update existing task
- `delete(task_id: int) -> bool`: Remove task
- `exists(task_id: int) -> bool`: Check if task exists
- `get_next_id() -> int`: Generate next sequential ID

**Characteristics**:
- Thread-safe not required (single-threaded console app)
- Data lost when application exits
- No persistence mechanism
- Sequential ID generation

---

## 8. Error Handling Strategy

### 8.1 Error Categories

**User Input Errors**: Recoverable
- Invalid choice from menu
- Invalid task ID
- Validation failures
- Strategy: Show error, prompt again

**System Errors**: Unexpected
- Memory issues
- Unexpected exceptions
- Strategy: Log error, show user-friendly message, graceful shutdown

### 8.2 Error Message Format

```
✗ Error: {clear description}
  {suggestion or help text}
```

Examples:
```
✗ Error: Task with ID 99 not found
  Use option 2 to view all tasks

✗ Error: Title must be between 1 and 100 characters
  Please enter a shorter title
```

---

## 9. Testing Strategy

### 9.1 Test Coverage Requirements

**Domain Layer**:
- Task creation with valid/invalid data
- Task state transitions (complete/incomplete)
- Task updates with validation
- Timestamp management

**Business Logic Layer**:
- All CRUD operations
- Error cases and edge cases
- ID generation
- Business rule enforcement

**Storage Layer**:
- Add, retrieve, update, delete operations
- Empty repository handling
- Non-existent ID handling

**Interface Layer**:
- Input validation
- Menu navigation
- Error display
- Success feedback

### 9.2 Test Scenarios

**Scenario 1: First-Time User**
1. Start application (empty state)
2. View tasks (see empty message)
3. Add first task
4. View tasks (see task)

**Scenario 2: Complete Task Lifecycle**
1. Add task
2. View task
3. Update task
4. Mark complete
5. Mark incomplete
6. Delete task

**Scenario 3: Error Handling**
1. Try to update non-existent task
2. Try to delete non-existent task
3. Enter invalid title (too long)
4. Enter invalid menu choice

---

## 10. Implementation Guidelines

### 10.1 Code Organization

```
src/
├── main.py                      # Entry point, main loop
├── domain/
│   ├── __init__.py
│   └── task.py                  # Task entity with business rules
├── services/
│   ├── __init__.py
│   └── todo_service.py          # Business logic and use cases
├── storage/
│   ├── __init__.py
│   ├── repository_interface.py # Abstract interface
│   └── in_memory_repository.py # In-memory implementation
└── interface/
    ├── __init__.py
    └── console.py               # CLI interface
```

### 10.2 Dependency Flow

- `main.py` instantiates console interface
- Console interface depends on todo service
- Todo service depends on repository interface
- In-memory repository implements interface
- Domain entities have no dependencies

### 10.3 Key Design Patterns

**Repository Pattern**: Abstract storage behind interface
**Service Layer**: Encapsulate business logic
**Entity Pattern**: Rich domain model with behavior
**Dependency Injection**: Pass dependencies to constructors

---

## 11. Acceptance Testing

### 11.1 Acceptance Test Cases

**AT-1: Add Task Successfully**
```
Given the application is running
When I select "Add Task"
And I enter title "Buy groceries"
And I enter description "Milk, eggs, bread"
Then task is created with ID 1
And success message is displayed
And task appears in view with status incomplete
```

**AT-2: View All Tasks**
```
Given I have added 3 tasks
When I select "View All Tasks"
Then I see all 3 tasks
And each task shows ID, Status, Title, Description
And completed tasks show [✓]
And incomplete tasks show [ ]
```

**AT-3: Update Task**
```
Given task with ID 1 exists with title "Old Title"
When I select "Update Task"
And I enter ID 1
And I enter new title "New Title"
And I press Enter for description
Then task 1 title is updated to "New Title"
And description remains unchanged
And success message is displayed
```

**AT-4: Delete Task**
```
Given task with ID 2 exists
When I select "Delete Task"
And I enter ID 2
And I confirm with "yes"
Then task 2 is deleted
And task 2 no longer appears in view
And success message is displayed
```

**AT-5: Toggle Completion**
```
Given task with ID 1 exists with status incomplete
When I select "Mark Complete/Incomplete"
And I enter ID 1
Then task 1 status changes to complete
And view shows task 1 with [✓]
When I select "Mark Complete/Incomplete" again
And I enter ID 1
Then task 1 status changes to incomplete
And view shows task 1 with [ ]
```

### 11.2 Definition of Done

A feature is complete when:
1. Implementation matches specification
2. All acceptance criteria met
3. Error cases handled
4. Code follows architecture guidelines
5. Type hints and docstrings present
6. Manual testing passes all test cases

---

## 12. Future Considerations

### 12.1 Phase-II Preparation

This implementation should facilitate:
- Swapping in-memory repository for database repository
- Adding configuration file for database connection
- Extending Task model with new fields
- Adding new features without modifying core

### 12.2 Extensibility Points

- Repository interface allows storage replacement
- Service layer allows adding new operations
- Console interface allows adding new commands
- Domain model allows adding new attributes

---

## 13. Glossary

| Term | Definition |
|------|------------|
| Task | A single todo item with title, description, and completion status |
| CRUD | Create, Read, Update, Delete operations |
| Repository | Abstraction for data storage and retrieval |
| Service Layer | Business logic that orchestrates domain objects |
| Domain Model | Core business entities and rules |
| Use Case | Single business operation (e.g., "Add Task") |
| Entity | Domain object with unique identity |
| Clean Architecture | Architectural pattern with dependency rule |

---

## 14. References

- Constitution.md: Project principles and rules
- CLAUDE.md: AI assistant development guidelines
- README.md: User setup and usage instructions

---

## 15. Approval & Sign-off

| Role | Name | Date | Status |
|------|------|------|--------|
| Product Architect | System | 2025-12-30 | Approved |
| Technical Lead | System | 2025-12-30 | Approved |

---

**Specification Status**: Active
**Next Review Date**: Upon Phase-II initiation
**Change Control**: All changes require specification version update
