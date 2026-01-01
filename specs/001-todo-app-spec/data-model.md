# Data Model: Todo In-Memory Console Application

## Task Entity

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

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete

### Relationships
- No direct relationships with other entities (standalone entity)

### Validation Rules
1. Title must not be empty or None
2. Title length must be between 1 and 100 characters
3. Description length, if provided, must be between 1 and 500 characters
4. Completed status must be a boolean value
5. ID must be a valid UUID string format

## In-Memory Repository Structure

### Storage Format
```python
tasks: Dict[str, Task] = {}
```
Where:
- Key: Task ID (UUID string)
- Value: Task entity instance

### Operations
- **Create**: Add new task to dictionary with generated UUID as key
- **Read**: Retrieve task by UUID key (O(1) lookup)
- **Update**: Modify existing task in dictionary
- **Delete**: Remove task by UUID key
- **List All**: Return all values in the dictionary