# Data Model: Todo App Phase III Advanced Features

## Enhanced Task Entity

### Fields
- **id** (str): Unique identifier for the task (UUID string format)
  - Required: Yes
  - Validation: Must be a valid UUID string format
- **title** (str): Title of the task
  - Required: Yes
  - Validation: Must be 1-100 characters, non-empty
- **description** (str): Optional description of the task
  - Required: No (can be None or empty string)
  - Validation: If provided, must be 1-500 characters
- **completed** (bool): Status of the task
  - Required: Yes
  - Validation: Must be a boolean value (True/False)
  - Default: False
- **priority** (str): Priority level of the task
  - Required: No (can be None)
  - Validation: Must be one of "high", "medium", "low" (case-insensitive)
  - Default: None
- **tags** (list[str]): Categories associated with the task
  - Required: No (can be None or empty list)
  - Validation: If provided, must be a list of 1-10 strings, each 1-30 characters
  - Default: None
- **due_date** (datetime): Due date and time for the task
  - Required: No (can be None)
  - Validation: If provided, must be a valid datetime in the future
  - Default: None
- **recurrence_rule** (dict): Rule defining how the task recurs
  - Required: No (can be None)
  - Validation: If provided, must be a dict with valid recurrence pattern
  - Default: None
  - Structure: {
      "pattern": "daily"|"weekly"|"monthly"|"yearly", 
      "interval": int (positive), 
      "end_condition": {
        "type": "after_occurrences"|"on_date",
        "value": int|datetime
      }
    }
- **reminders** (list[dict]): List of reminder configurations
  - Required: No (can be None or empty list)
  - Validation: If provided, must be a list of 1-5 reminder dicts
  - Default: None
  - Structure: [
      {
        "relative_to": "due_date",
        "time_before": int (minutes),
        "message": str (optional custom message)
      }
    ]

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete
- **Priority change**: When user updates task priority
- **Tags change**: When user updates task tags
- **Due date change**: When user updates task due date
- **Recurrence change**: When user updates task recurrence rule
- **Reminder change**: When user updates task reminders

### Relationships
- No direct relationships with other entities (standalone entity)

### Validation Rules
1. Title must not be empty or None
2. Title length must be between 1 and 100 characters
3. Description length, if provided, must be between 1 and 500 characters
4. Completed status must be a boolean value
5. ID must be a valid UUID string format
6. Priority must be one of "high", "medium", "low" (case-insensitive) or None
7. Tags must be a list of 1-10 strings if provided
8. Each tag must be 1-30 characters and follow standard naming conventions
9. Due date must be a valid datetime in the future if provided
10. Recurrence rule must follow the specified structure if provided
11. Reminders must be a list of 1-5 valid reminder dictionaries if provided

## Enhanced In-Memory Repository Structure

### Storage Format
```python
tasks: Dict[str, Task] = {}
```
Where:
- Key: Task ID (UUID string)
- Value: Enhanced Task entity instance

### Additional Indexes for Performance
```python
# Index for efficient due date operations
due_date_index: Dict[date, List[Task]] = {}  # date -> list of tasks due on that date

# Index for efficient recurrence operations
recurring_tasks: List[Task] = []  # List of all tasks with recurrence rules

# Index for efficient reminder operations
reminder_index: Dict[datetime, List[Task]] = {}  # datetime -> list of tasks with reminders at that time
```

### Operations
- **Create**: Add new task to dictionary and update all relevant indexes
- **Read**: Retrieve task by UUID key (O(1) lookup)
- **Update**: Modify existing task in dictionary and update all relevant indexes
- **Delete**: Remove task by UUID key and update all relevant indexes
- **List All**: Return all values in the dictionary
- **Search**: Find tasks by substring matching in title, description, or tags
- **Filter**: Return tasks matching specific criteria (priority, status, tags, due dates)
- **Sort**: Return tasks ordered by specific attributes (priority, title, due date, completion status)
- **Get Due Soon**: Return tasks with due dates approaching
- **Get Recurring**: Return tasks with recurrence rules
- **Get Pending Reminders**: Return tasks with pending reminders