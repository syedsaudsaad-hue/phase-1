# Quickstart Guide: Todo App Phase III Advanced Features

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

### Add a Task with Due Date and Recurrence
```bash
# Add a task with due date only
python -m src.main add --title "Submit quarterly report" --due-date "2025-03-31T23:59:59"

# Add a task with due date and recurrence pattern
python -m src.main add --title "Weekly team meeting" --due-date "2025-02-05T10:00:00" --recurrence "weekly"

# Add a task with due date, recurrence, and reminder
python -m src.main add --title "Doctor appointment" --due-date "2025-02-15T14:30:00" --recurrence "none" --reminder "1d"
```

### List Tasks with Filtering and Sorting
```bash
# View all tasks
python -m src.main list

# View tasks sorted by due date
python -m src.main list --sort due-date

# View tasks due soon
python -m src.main list --filter due-soon

# View only high priority tasks
python -m src.main list --filter priority --value high
```

### Update a Task
```bash
# Update a task's due date
python -m src.main update --id <task-id> --due-date "2025-04-15T18:00:00"

# Update a task's recurrence pattern
python -m src.main update --id <task-id> --recurrence "monthly"
```

### Check Reminders
```bash
# Check for upcoming reminders
python -m src.main check-reminders
```

### Generate Recurrences
```bash
# Generate new instances for recurring tasks
python -m src.main generate-recurrences
```

## Example Workflow
```bash
# 1. Add a recurring task
python -m src.main add --title "Pay rent" --due-date "2025-02-01T00:00:00" --recurrence "monthly" --reminder "3d"

# 2. Add a one-time task with due date
python -m src.main add --title "Project deadline" --due-date "2025-02-15T23:59:59" --priority high

# 3. View tasks due soon
python -m src.main list --filter due-soon

# 4. Check for upcoming reminders
python -m src.main check-reminders

# 5. Generate new instances for recurring tasks
python -m src.main generate-recurrences

# 6. View all tasks again to see changes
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
python -m src.main check-reminders --help
python -m src.main generate-recurrences --help
```

## Error Handling
- Invalid commands will display usage information
- Invalid task IDs will show "Task not found" message
- Empty titles will result in "Title cannot be empty" error
- Invalid due dates will show "Due date must be a valid future date" error
- Invalid recurrence patterns will show "Recurrence must be one of: daily, weekly, monthly, yearly" error
- Other validation errors will show descriptive messages

## Advanced Features

### Recurrence Patterns
- `daily`: Recurs every day
- `weekly`: Recurs every week on the same weekday
- `monthly`: Recurs every month on the same day
- `yearly`: Recurs every year on the same date

### Reminder Configuration
Reminders are checked when the `check-reminders` command is run. The system will notify you of any tasks with due dates approaching based on your reminder settings.

### CLI-Based Operation
This application operates entirely through the command line and does not require background processes. To receive regular reminders, you can schedule the `check-reminders` command to run periodically using your system's scheduler (cron on Linux/MacOS, Task Scheduler on Windows).