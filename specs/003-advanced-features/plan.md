# Implementation Plan: Todo App Phase III Advanced Features

**Branch**: `003-advanced-features` | **Date**: 2025-01-01 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/003-advanced-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of Phase III (Advanced Level) features for the Todo application, including due date handling, recurring task rules, and CLI-based reminder functionality. The implementation extends the existing in-memory console application while maintaining clean architecture principles and all constitution constraints, particularly the requirement for deterministic logic without background processes.

## Technical Context

**Language/Version**: Python 3.13+ (as required by constitution)
**Primary Dependencies**: Standard library only (as required by constitution - no external dependencies unless absolutely necessary)
**Storage**: In-memory only (as required by constitution - no external storage, databases, or file persistence)
**Testing**: pytest for unit and integration tests (standard Python testing framework)
**Target Platform**: Cross-platform console application (Windows, macOS, Linux)
**Project Type**: Single console application
**Performance Goals**: Fast in-memory operations with sub-second response times for all user actions, including date calculations and recurrence evaluations
**Constraints**: Must comply with all constitution principles including clean architecture, no feature creep beyond Basic Level, simple CLI interaction, and no background daemons or schedulers
**Scale/Scope**: Single-user console application with reasonable limits on number of tasks (up to 10,000 tasks), recurring tasks (up to 100 recurring patterns), and date range (supporting dates up to 10 years in the future)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [X] Spec-Driven Development: All development follows spec-driven methodology
- [X] In-Memory Storage Only: No external storage, databases, or file persistence
- [X] Clean Architecture: Clear separation of concerns maintained
- [X] Python 3.13+ Compliance: Code compatible with Python 3.13+
- [X] Simple CLI Interaction: Intuitive command-line interface
- [X] Task Entity Standard: Each task has id, title, description, completed status
- [X] Code Quality: Code is readable, testable, and modular
- [X] No feature creep: Implementation stays within Basic Level requirements
- [X] Advanced Features Constraints: No background daemons or schedulers, deterministic recurring logic, CLI-based reminders only

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── entities/
│   └── task.py              # Enhanced Task entity with due date, recurrence, and reminder fields
├── use_cases/
│   ├── task_manager.py      # Extended business logic for date, recurrence, and reminder operations
│   └── exceptions.py        # Custom exceptions for task operations
├── adapters/
│   ├── cli_adapter.py       # Enhanced CLI interface with new commands
│   └── in_memory_repo.py    # Enhanced in-memory repository with date/recurrence operations
├── main.py                  # Application entry point
└── config/
    └── settings.py          # Application settings and constants

tests/
├── unit/
│   ├── entities/
│   │   └── test_task.py
│   ├── use_cases/
│   │   └── test_task_manager.py
│   └── adapters/
│       └── test_cli_adapter.py
├── integration/
│   └── test_end_to_end.py
└── fixtures/
    └── sample_tasks.py
```

**Structure Decision**: Single project structure selected with clean architecture layers:
- entities: Domain models (Enhanced Task entity with date, recurrence, and reminder fields)
- use_cases: Business logic (Extended TaskManager with date, recurrence, and reminder operations)
- adapters: Interface adapters (Enhanced CLI, enhanced in-memory storage)
- main.py: Application entry point
- config: Settings and constants
This structure follows the clean architecture principles required by the constitution.

## Module Breakdown

### Core Modules

1. **entities/task.py**
   - Enhanced Task entity with due date, recurrence rule, and reminder fields
   - Implements validation for new properties
   - Provides methods for date calculations and recurrence evaluation

2. **use_cases/task_manager.py**
   - Extended business logic for date, recurrence, and reminder operations
   - Validation of inputs before operations
   - Coordination between entities and repository
   - Recurrence algorithm implementation

3. **use_cases/exceptions.py**
   - Custom exception classes for different error scenarios
   - Proper error categorization for handling

4. **adapters/in_memory_repo.py**
   - Enhanced in-memory storage implementation with date/recurrence operations
   - CRUD operations for tasks with new properties
   - Date-based indexing for efficient querying
   - Thread-safe operations if needed

5. **adapters/cli_adapter.py**
   - Enhanced CLI command parsing and routing for new features
   - User input validation for new operations
   - Output formatting for new features
   - CLI-based reminder functionality

6. **config/settings.py**
   - Application constants and settings
   - Default values and limits for new features
   - Date and recurrence configuration

7. **main.py**
   - Application entry point
   - Dependency injection setup
   - CLI argument parsing
   - Deterministic reminder checking

## CLI Flow

### Command Structure
```
todo-app [command] [options]
```

### Available Commands (Enhanced)
- `add` - Add a new task (with due date, recurrence, and reminders)
  - Usage: `todo-app add --title "Task Title" --due-date "2025-12-31" --recurrence "weekly" --reminder "1d"`
- `list` - View all tasks (with filtering and sorting options)
  - Usage: `todo-app list --filter due-soon --sort due-date`
- `update` - Update an existing task (with due date, recurrence, and reminders)
  - Usage: `todo-app update --id <task_id> --due-date "2025-12-31" --recurrence "monthly"`
- `check-reminders` - Check for upcoming reminders
  - Usage: `todo-app check-reminders`
- `generate-recurrences` - Generate new instances for recurring tasks
  - Usage: `todo-app generate-recurrences`

### CLI Flow Diagram
1. User enters command
2. CLI adapter parses arguments
3. Input validation occurs
4. Task manager processes request
5. Repository updates/queries data
6. Response formatted and returned to user
7. For reminder checking: evaluate all tasks with reminders against current time

## Data Handling Approach

### Enhanced In-Memory Storage
- Uses Python dictionary with task ID as key
- Additional indexes for efficient date and recurrence operations
- Thread-safe operations using locks if concurrent access needed
- Automatic ID generation using UUID or incrementing counter
- Data exists only during application runtime

### Enhanced Task Lifecycle
1. **Creation**: User adds task → Validation → ID generation → Storage with due date/recurrence/reminder
2. **Reading**: User requests tasks → Retrieval from storage → Filtering/sorting if requested → Formatting → Display
3. **Update**: User updates task → Validation → Modification in storage
4. **Deletion**: User deletes task → Removal from storage
5. **State Change**: User marks complete/incomplete → Status update in storage
6. **Recurrence**: System evaluates recurrence rules → Generates new task instances
7. **Reminder**: System checks reminder times → Notifies user via CLI

### Validation Strategy
- Due dates: Must be valid dates in the future
- Recurrence: Valid patterns only (daily, weekly, monthly, yearly)
- Reminders: Valid time units (hours, days, weeks before due date)
- Title: Required, non-empty, length-limited
- Description: Optional, length-limited
- ID: Valid format check during operations
- Status: Valid state transitions only

## Error Handling Strategy

### Exception Hierarchy
- `TaskError` (base exception)
  - `InvalidTaskError` (invalid task data)
  - `TaskNotFoundError` (task not found for operations)
  - `ValidationError` (input validation failures)
  - `DateError` (date-related errors)
  - `RecurrenceError` (recurrence-related errors)

### Error Handling Approach
1. **Input Validation**: Validate all user inputs at the CLI adapter layer
2. **Business Logic Validation**: Validate operations in the task manager
3. **Error Propagation**: Allow exceptions to bubble up with context
4. **User-Friendly Messages**: Convert technical errors to user-understandable messages
5. **Graceful Degradation**: Handle errors without crashing the application

### Error Scenarios
- Invalid task ID: Return "Task with ID <id> not found"
- Empty title: Return "Task title cannot be empty"
- Invalid due date: Return "Due date must be a valid future date"
- Invalid recurrence: Return "Recurrence must be one of: daily, weekly, monthly, yearly"
- Invalid command: Return usage information
- System errors: Log technical details, return generic message to user

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
