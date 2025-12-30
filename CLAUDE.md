# CLAUDE.md - AI Assistant Development Guide

**Project**: Todo Application - The Evolution of Todo
**Phase**: Phase-I (In-Memory Console Application)
**Version**: 1.0.0
**Last Updated**: 2025-12-30

---

## Purpose

This document provides instructions for AI assistants (like Claude Code) working on this project. It ensures consistency with project principles, architecture, and development practices.

---

## Project Context

### What This Project Is

This is Phase-I of a multi-phase evolution demonstrating professional software development:

- **Current Phase**: Console-based todo app with in-memory storage
- **Architecture**: Clean architecture with strict layer separation
- **Development**: Spec-driven with comprehensive documentation
- **Purpose**: Foundation for evolution to cloud-native AI systems

### Project Theme

"The Evolution of Todo — From CLI to Cloud-Native AI Systems"

Each phase builds on previous phases while maintaining clean architecture and evolvability.

---

## Core Documents (Read These First)

Before making any changes, familiarize yourself with:

1. **Constitution.md** - Project principles, rules, constraints
2. **specs/phase-1-spec-v1.0.0.md** - Complete functional specifications
3. **IMPLEMENTATION_PLAN.md** - Implementation strategy and testing
4. **README.md** - User-facing documentation

These documents are authoritative. When in doubt, refer to them.

---

## Development Rules

### 1. Spec-Driven Development (CRITICAL)

**Never write code without a specification.**

Process for changes:
1. Check if change is covered by existing spec
2. If yes: Implement according to spec
3. If no: Create/update spec first, then implement

**Spec Versioning:**
- Breaking changes: Major version bump (2.0.0)
- New features: Minor version bump (1.1.0)
- Bug fixes: Patch version bump (1.0.1)

### 2. Constitutional Compliance

All changes must comply with `Constitution.md`:

- Follow clean architecture principles
- Maintain layer separation
- No boilerplate shortcuts
- Quality over speed
- Explicit over implicit

**Layer Dependencies:**
```
Interface Layer
    ↓
Services Layer
    ↓
Domain Layer ← Storage Layer
```

Never violate dependency direction. Inner layers never depend on outer layers.

### 3. Code Quality Standards

**Required for all code:**
- Type hints on all function signatures
- Docstrings on all public functions and classes
- PEP 8 compliance (100 char line limit)
- No TODOs or placeholder comments
- Clear, descriptive variable names

**Forbidden:**
- Magic numbers without constants
- Deep nesting (max 3 levels)
- Functions > 50 lines
- Global state
- Implicit dependencies

---

## Architecture Overview

### Layer Responsibilities

**Domain Layer** (`src/domain/`):
- Pure Python entities (Task)
- Business validation rules
- No external dependencies
- Immutable IDs

**Storage Layer** (`src/storage/`):
- Repository interface (abstract)
- In-memory implementation (concrete)
- Easy to replace with database
- ID generation logic

**Services Layer** (`src/services/`):
- Business logic orchestration
- Use case implementations
- Error handling
- Depends on repository interface (not implementation)

**Interface Layer** (`src/interface/`):
- Console UI only
- User input validation
- Output formatting
- Depends on services (not domain or storage directly)

### Key Patterns

**Repository Pattern**: Storage abstracted behind interface
**Service Layer**: Business logic centralized
**Dependency Injection**: Dependencies passed to constructors
**Rich Domain Model**: Entities contain behavior, not just data

---

## Making Changes

### Adding a New Feature

1. **Specification First**:
   - Document feature in spec with version bump
   - Define acceptance criteria
   - Identify affected layers

2. **Implementation**:
   - Start with domain layer (if new entity/validation)
   - Add repository methods (if storage needed)
   - Implement service method
   - Add console interface handler
   - Update main.py if needed

3. **Documentation**:
   - Update README.md usage section
   - Update IMPLEMENTATION_PLAN.md if architecture changes
   - Add to Constitutional amendments if principles change

### Fixing a Bug

1. **Verify Against Spec**:
   - Is current behavior specified?
   - Is bug in implementation or spec?

2. **Fix**:
   - If implementation bug: Fix code, maintain spec
   - If spec bug: Update spec version, then fix code

3. **Test**:
   - Verify fix resolves issue
   - Check no regressions
   - Update test cases in IMPLEMENTATION_PLAN.md

### Refactoring

**Allowed:**
- Extract methods for clarity
- Rename for better semantics
- Improve comments/docstrings
- Performance optimizations (with measurement)

**Forbidden:**
- Changing public APIs without spec update
- Breaking layer boundaries
- Adding features disguised as refactoring
- Premature optimization

---

## Common Tasks

### Adding a New Task Field

1. Update spec (major/minor version)
2. Add field to `Task` entity in `src/domain/task.py`
3. Update validation in Task constructor/setters
4. Update `to_dict()` method
5. Update repository if needed
6. Update service methods if needed
7. Update console display in `src/interface/console.py`
8. Test all affected operations

### Changing Validation Rules

1. Update spec with new rules
2. Modify validation in `Task` entity
3. Update error messages
4. Update console input validation if needed
5. Update README.md with new constraints

### Adding a New Menu Option

1. Update spec with new use case
2. Implement service method
3. Add console handler method
4. Add menu option in `display_menu()`
5. Add case in `run()` method
6. Update README.md usage guide

### Swapping Storage Implementation

This is intentionally easy due to repository pattern:

1. Create new repository class implementing `TaskRepository`
2. Implement all interface methods
3. In `src/main.py`, instantiate new repository instead of `InMemoryTaskRepository`
4. No changes needed to service or interface layers

Example:
```python
# Before
repository = InMemoryTaskRepository()

# After (hypothetical)
repository = SQLiteTaskRepository("todo.db")
```

---

## Error Handling Strategy

### User Errors (Recoverable)

**Examples**: Invalid input, task not found, validation failures

**Handling**:
- Catch in console interface
- Display friendly error message
- Prompt again or return to menu
- Never crash

**Message Format**:
```
✗ Error: {clear description}
  {helpful suggestion}
```

### System Errors (Unexpected)

**Examples**: Unhandled exceptions, programming errors

**Handling**:
- Catch in main.py
- Display generic error
- Log details (if logging added in future)
- Graceful shutdown

**Message Format**:
```
✗ Unexpected error occurred: {exception}
Application will now exit.
```

---

## Testing Guidelines

### Manual Testing

Use checklist in `IMPLEMENTATION_PLAN.md` section "Manual Testing Checklist"

**Critical paths to test after changes:**
- Add task (valid and invalid input)
- View tasks (empty and populated)
- Update task (all field combinations)
- Delete task (with and without confirmation)
- Toggle completion
- All error cases

### Verification Criteria

Code is correct when:
1. Matches specification exactly
2. All manual tests pass
3. Error messages are clear and actionable
4. Layer boundaries not violated
5. Type hints and docstrings present
6. No regressions in existing features

---

## Common Mistakes to Avoid

### 1. Violating Layer Boundaries

**Wrong:**
```python
# In console.py
task = Task(1, "title")  # Console creating domain objects directly
```

**Right:**
```python
# In console.py
task = self._service.create_task("title")  # Go through service
```

### 2. Service Layer UI Logic

**Wrong:**
```python
# In todo_service.py
print("Task created successfully!")  # Service doing UI
```

**Right:**
```python
# In todo_service.py
return task  # Service returns data

# In console.py
self.display_success("Task created successfully!")  # Console does UI
```

### 3. Missing Validation

**Wrong:**
```python
# Assume input is valid
task = Task(id, title)
```

**Right:**
```python
# Validate in entity
try:
    task = Task(id, title)
except ValueError as e:
    # Handle validation error
```

### 4. Inconsistent Error Messages

**Wrong:**
```python
print("ERROR!!! Task not found")  # Inconsistent format
```

**Right:**
```python
self.display_error("Task with ID {id} not found")  # Consistent helper
```

### 5. Modifying Code Without Reading

**Wrong:**
- User asks to "add feature X"
- You write code immediately

**Right:**
- Read relevant files first
- Understand existing patterns
- Follow established conventions
- Implement consistently

---

## Phase Transition Guidelines

### Preparing for Phase-II (Database)

When transitioning to database storage:

**DO:**
- Create new repository implementation
- Keep in-memory version for testing
- Add configuration for database connection
- Maintain service/interface layers unchanged

**DON'T:**
- Modify service layer
- Change domain entities (unless spec updated)
- Break existing console interface
- Remove in-memory repository (keep for tests)

**Constitutional Update Required:**
- Update constraints section
- Add new technical standards
- Document migration strategy

---

## Best Practices

### Code Organization

- One class per file (except small related classes)
- Imports at top (standard → third-party → local)
- Constants in SCREAMING_SNAKE_CASE
- Private attributes with underscore prefix

### Naming Conventions

- Functions/methods: `verb_noun()` (e.g., `get_task`, `create_task`)
- Classes: `PascalCase` (e.g., `TodoService`, `ConsoleInterface`)
- Variables: `snake_case` (e.g., `task_id`, `new_title`)
- Constants: `SCREAMING_SNAKE_CASE` (e.g., `STATUS_COMPLETE`)

### Documentation

- Docstrings use Google style
- Include Args, Returns, Raises sections
- Describe what, not how
- Update docstrings when changing behavior

### Comments

- Explain why, not what
- Avoid obvious comments
- Document business rules
- Mark non-obvious optimizations

---

## Working with Specs

### Reading Specs

Sections to focus on:
- **Functional Requirements**: What to build
- **Acceptance Criteria**: Definition of done
- **Business Rules**: Logic to implement
- **Error Cases**: What to validate

### Updating Specs

Template for new feature spec:

```markdown
### FR-X: Feature Name

**Priority**: Must Have / Should Have / Nice to Have
**Description**: One-sentence description

**Acceptance Criteria**:
- AC-X.1: Specific, testable criterion
- AC-X.2: Another criterion

**Business Rules**:
- BR-X.1: Rule to enforce
- BR-X.2: Another rule

**Error Cases**:
- E-X.1: Error condition → Error message
```

---

## Project-Specific Conventions

### Task IDs

- Start at 1 (not 0)
- Sequential integers
- Never reused after deletion
- Unique across lifetime

### Status Display

- Complete: `[✓]`
- Incomplete: `[ ]`
- Consistent across all displays

### Input Handling

- Always strip whitespace
- Validate before processing
- Clear error messages
- Allow retry on error

### Success/Error Display

```python
# Success
self.display_success("Action completed successfully!")

# Error
self.display_error("Clear description of what went wrong")
```

---

## Emergency Procedures

### If Build/Run Fails

1. Check Python version (must be 3.13+)
2. Check working directory (must be project root)
3. Check for syntax errors
4. Check imports are correct
5. Run: `python src/main.py`

### If Tests Fail

1. Review changed files
2. Check against spec
3. Verify layer boundaries
4. Check error handling
5. Review validation logic

### If Spec Contradicts Constitution

Constitution takes precedence. Either:
1. Update spec to match Constitution, or
2. Amend Constitution (with documentation)

---

## Questions to Ask Yourself

Before committing changes:

- [ ] Does this match the specification?
- [ ] Are layer boundaries respected?
- [ ] Are type hints present?
- [ ] Are docstrings updated?
- [ ] Are error messages clear?
- [ ] Is validation comprehensive?
- [ ] Is the code DRY (Don't Repeat Yourself)?
- [ ] Would this work for Phase-II transition?
- [ ] Is this the simplest solution?
- [ ] Is this explicitly better than implicitly?

---

## Resources

### Primary References

1. **Constitution.md** - Principles and rules
2. **specs/phase-1-spec-v1.0.0.md** - Requirements
3. **IMPLEMENTATION_PLAN.md** - Strategy and testing

### Architecture References

- Clean Architecture by Robert C. Martin
- Domain-Driven Design by Eric Evans
- Repository Pattern (DDD)
- Service Layer Pattern

### Python References

- PEP 8 (Style Guide)
- PEP 484 (Type Hints)
- Python 3.13 Documentation

---

## Change Log Template

When making significant changes, document:

```markdown
## Change: [Brief Description]
**Date**: YYYY-MM-DD
**Type**: Feature / Bug Fix / Refactor
**Spec Version**: X.Y.Z
**Files Changed**:
- src/path/to/file.py

**Rationale**: Why this change was made

**Testing**: How it was verified

**Migration**: Any breaking changes or migration steps
```

---

## Collaboration Guidelines

### With Human Developers

- Follow all rules in this document
- Explain architectural decisions
- Reference spec sections in comments
- Suggest improvements with rationale

### With Other AI Assistants

- Maintain consistency with this guide
- Reference Constitution for disputes
- Update specs, not just code
- Document all decisions

---

## Success Criteria

You're doing it right when:

1. Specs are updated before code
2. All layers properly separated
3. Error messages are helpful
4. Code is self-documenting
5. Type hints are comprehensive
6. Tests pass consistently
7. README stays accurate
8. Constitution compliance maintained

---

## Final Checklist

Before considering work complete:

- [ ] Specification updated (if needed)
- [ ] Code implements spec exactly
- [ ] Type hints on all functions
- [ ] Docstrings on all public APIs
- [ ] Error handling comprehensive
- [ ] Manual tests pass
- [ ] README updated (if user-facing change)
- [ ] Layer boundaries respected
- [ ] No TODOs or placeholders
- [ ] Code reviewed against Constitution

---

**Remember**: This project prioritizes quality, clarity, and evolvability over speed. Take time to do it right. The clean architecture and comprehensive specs will pay dividends in future phases.

**Constitutional Authority**: This document is subordinate to Constitution.md. In case of conflict, Constitution prevails.

---

**Version**: 1.0.0
**Maintained By**: Project Team
**Review Frequency**: Each phase transition
**Next Review**: Phase-II initiation
