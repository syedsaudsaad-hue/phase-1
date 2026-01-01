# Quickstart Guide: Todo App Phase II Enhancements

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

### Add a Task with Priority and Tags
```bash
# Add a task with priority and tags
python -m src.main add --title "Review quarterly reports" --priority high --tags work,finance

# Add a task with due date
python -m src.main add --title "Team meeting" --due-date "2025-02-15T10:00:00"

# Add a recurring task
python -m src.main add --title "Weekly status report" --recurrence weekly --due-date "2025-02-19T17:00:00"

# Add a task with reminder
python -m src.main add --title "Doctor appointment" --due-date "2025-02-20T14:30:00" --reminder "1d"
```

### List Tasks with Filtering and Sorting
```bash
# View all tasks
python -m src.main list

# View tasks sorted by priority
python -m src.main list --sort priority --order desc

# View tasks sorted by due date
python -m src.main list --sort due-date --order asc

# View only incomplete tasks
python -m src.main list --filter incomplete

# View tasks due soon
python -m src.main list --filter due-soon

# View overdue tasks
python -m src.main list --filter overdue
```

### Update a Task
```bash
# Update a task's priority
python -m src.main update --id <task-id> --priority high

# Update a task's tags
python -m src.main update --id <task-id> --tags personal,health

# Update a task's due date
python -m src.main update --id <task-id> --due-date "2025-03-01T09:00:00"

# Mark a task as complete and update priority
python -m src.main update --id <task-id> --completed true --priority low
```

### Search and Filter Tasks
```bash
# Search for tasks containing a keyword
python -m src.main search --query "report"

# Filter tasks by priority
python -m src.main filter --priority high

# Filter tasks by tag
python -m src.main filter --tag work

# Filter tasks by completion status
python -m src.main filter --completed true

# Filter tasks by due date range
python -m src.main filter --due-from "2025-01-01T00:00:00" --due-to "2025-12-31T23:59:59"
```

### Sort Tasks
```bash
# Sort tasks by priority (descending)
python -m src.main sort --by priority --order desc

# Sort tasks by due date (ascending)
python -m src.main sort --by due-date --order asc

# Sort tasks by title (alphabetical)
python -m src.main sort --by title --order asc
```

## Example Workflow
```bash
# 1. Add tasks with various features
python -m src.main add --title "Prepare presentation" --priority high --tags work,meeting --due-date "2025-02-28T10:00:00"
python -m src.main add --title "Buy groceries" --priority medium --tags personal --due-date "2025-02-25T18:00:00"
python -m src.main add --title "Call dentist" --priority low --tags personal,health

# 2. View all tasks
python -m src.main list

# 3. Filter to see only high priority tasks
python -m src.main filter --priority high

# 4. Sort tasks by due date
python -m src.main sort --by due-date --order asc

# 5. Search for tasks with "presentation" in title
python -m src.main search --query "presentation"

# 6. Update a task's priority and due date
python -m src.main update --id <task-id> --priority high --due-date "2025-02-27T09:00:00"

# 7. Mark a task as complete
python -m src.main complete --id <task-id>
```

## Getting Help
```bash
# Show general help
python -m src.main --help

# Show help for specific command
python -m src.main add --help
python -m src.main list --help
python -m src.main update --help
python -m src.main search --help
python -m src.main filter --help
python -m src.main sort --help
```

## Error Handling
- Invalid commands will display usage information
- Invalid task IDs will show "Task not found" message
- Empty titles will result in "Title cannot be empty" error
- Invalid due dates will show "Invalid due date format" error
- Other validation errors will show descriptive messages
- System errors will log technical details but return user-friendly messages