
---
name: console-test
description: Test the Phase I console application interactively
---

Test the Python CLI console application manually through interaction.

## Usage
```
/console-test
```

## What it does
- Starts the console application
- Tests each CLI command:
  - Add task with title and description
  - View task list with status
  - Delete task by ID
  - Update task details
  - Mark task complete/incomplete
  - Help command
- Validates in-memory storage
- Tests error handling
- Tests edge cases (empty input, invalid IDs, etc.)

## Test Coverage
1. **Create Task**
   - Valid title + description
   - Valid title only
   - Empty title (should fail)
   - Special characters

2. **Read Tasks**
   - List all tasks
   - List with status filters
   - Empty list

3. **Update Task**
   - Update title
   - Update description
   - Update status
   - Invalid ID (should fail)

4. **Delete Task**
   - Delete by valid ID
   - Delete by invalid ID (should fail)
   - Delete from empty list (should fail)

5. **Status Operations**
   - Mark complete
   - Mark incomplete
   - Toggle status

## Requirements
- Python 3.13+ installed
- Console app executable at `src/main.py`
- Virtual environment activated (optional but recommended)
