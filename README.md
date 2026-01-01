# Todo In-Memory Console Application

A simple, in-memory console todo application built with Python 3.13+. This application allows users to manage tasks through a command-line interface without any external storage dependencies.

## Features

- Add new tasks with title and optional description
- View all tasks with their status
- Update existing tasks
- Delete tasks
- Mark tasks as complete/incomplete
- In-memory storage (no external dependencies)

## Requirements

- Python 3.13 or higher

## Installation

The application is a pure Python application with no external dependencies. Simply clone or download the source code and run it directly.

```bash
# Clone the repository (when available)
git clone <repository-url>
cd <repository-directory>

# Or download and extract the source code
# Then navigate to the source directory
```

## Usage

### Add a Task
```bash
# Add a task with title only
python -m src.main add --title "Buy groceries"

# Add a task with title and description
python -m src.main add --title "Buy groceries" --description "Milk, bread, eggs, fruits"
```

### List All Tasks
```bash
# View all tasks
python -m src.main list
```

### Update a Task
```bash
# Update a task's title
python -m src.main update --id <task-id> --title "Updated title"

# Update a task's description
python -m src.main update --id <task-id> --description "Updated description"

# Update both title and description
python -m src.main update --id <task-id> --title "New title" --description "New description"
```

### Delete a Task
```bash
# Delete a task by ID
python -m src.main delete --id <task-id>
```

### Mark Task as Complete
```bash
# Mark a task as complete
python -m src.main complete --id <task-id>
```

### Mark Task as Incomplete
```bash
# Mark a task as incomplete
python -m src.main incomplete --id <task-id>
```

## Architecture

The application follows clean architecture principles:

- **entities/**: Domain models (Task entity)
- **use_cases/**: Business logic (TaskManager)
- **adapters/**: Interface adapters (CLI, in-memory storage)
- **config/**: Settings and constants
- **main.py**: Application entry point

## Design Principles

- **Spec-Driven Development**: All development follows spec-driven methodology
- **In-Memory Storage Only**: No external storage, databases, or file persistence
- **Clean Architecture**: Clear separation of concerns maintained
- **Python 3.13+ Compliance**: Code compatible with Python 3.13+
- **Simple CLI Interaction**: Intuitive command-line interface
- **Task Entity Standard**: Each task has id, title, description, completed status
- **Code Quality**: Code is readable, testable, and modular
- **No Feature Creep**: Implementation stays within Basic Level requirements

## Testing

To run the unit tests:

```bash
python test_todo_app.py
```

To run the functionality test:

```bash
python test_functionality.py
```

## License

This project is licensed under the terms specified in the project constitution.