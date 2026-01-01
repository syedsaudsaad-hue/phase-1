# Quickstart Guide: Todo In-Memory Console Application

## Prerequisites
- Python 3.13 or higher
- No additional dependencies required

## Installation
The application is a pure Python application with no external dependencies. Simply clone or download the source code and run it directly.

```bash
# Clone the repository (when available)
git clone <repository-url>
cd <repository-directory>

# Or download and extract the source code
# Then navigate to the source directory
```

## Running the Application
```bash
# Navigate to the project root directory
cd path/to/todo-app

# Run the application
python -m src.main

# Or if main.py is directly executable
python src/main.py
```

## Basic Usage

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

## Example Workflow
```bash
# 1. Add a few tasks
python -m src.main add --title "Write report" --description "Complete the quarterly report"
python -m src.main add --title "Schedule meeting" --description "Schedule team meeting for next week"

# 2. View all tasks
python -m src.main list

# 3. Mark a task as complete
python -m src.main complete --id <task-id-for-report>

# 4. Update a task
python -m src.main update --id <task-id-for-meeting> --description "Schedule team meeting for next Monday"

# 5. View all tasks again to see changes
python -m src.main list
```

## Getting Help
```bash
# Show general help
python -m src.main --help

# Show help for specific command
python -m src.main add --help
python -m src.main list --help
python -m src.main update --help
python -m src.main delete --help
python -m src.main complete --help
python -m src.main incomplete --help
```

## Error Handling
- Invalid commands will display usage information
- Invalid task IDs will show "Task not found" message
- Empty titles will result in "Title cannot be empty" error
- Other validation errors will show descriptive messages