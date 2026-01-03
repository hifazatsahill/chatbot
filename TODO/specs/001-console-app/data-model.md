# Data Model: Phase 0 Console Todo App

**Date**: 2026-01-03
**Feature**: Phase 0 Console Todo App
**Branch**: 001-console-app

## Overview

This document defines the data entities, their attributes, relationships, and state transitions for the Phase 0 console todo application. Phase 0 uses in-memory storage with simple data structures.

## Entities

### Task

Represents a single todo item in the application.

**Attributes**:

| Attribute    | Type    | Constraints                        | Description                                    |
|--------------|---------|-----------------------------------|------------------------------------------------|
| id           | int     | Unique, positive, auto-generated   | Sequential numeric identifier (starts at 1)    |
| description  | str     | 1-500 chars (after trim)          | Task description text                          |
| completed    | bool    | Default: False                    | Completion status (False=pending, True=done)   |

**Validation Rules**:
- `id`: Automatically assigned by TaskManager, immutable after creation
- `description`: Must not be empty or whitespace-only after trimming; max 500 characters
- `completed`: Boolean flag, toggleable via complete command

**Python Implementation** (using dataclass):
```python
from dataclasses import dataclass

@dataclass
class Task:
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        # Trim whitespace
        self.description = self.description.strip()

        # Validate description
        if not self.description:
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")

    def mark_complete(self) -> None:
        """Mark task as completed"""
        self.completed = True

    def display_description(self) -> str:
        """Return description truncated to 100 chars for display"""
        if len(self.description) <= 100:
            return self.description
        return self.description[:97] + "..."

    def __str__(self) -> str:
        """String representation for list display"""
        status = "[✓]" if self.completed else "[ ]"
        return f"{self.id}. {status} {self.display_description()}"
```

**State Diagram**:
```
┌──────────────┐
│   Created    │
│ (completed=  │
│    False)    │
└──────┬───────┘
       │
       │ complete command
       ▼
┌──────────────┐
│  Completed   │
│ (completed=  │
│    True)     │
└──────────────┘
       │
       │ delete command
       ▼
   (removed from list)
```

**Lifecycle**:
1. **Creation**: Task created via `add` command with auto-assigned ID
2. **Active (Pending)**: Task exists with `completed=False`
3. **Completed**: Task marked complete via `complete` command, `completed=True`
4. **Deleted**: Task removed from storage via `delete` command (no soft delete)

### TaskManager

Not a domain entity, but the in-memory storage and ID generation system.

**Attributes**:

| Attribute      | Type       | Description                                  |
|----------------|------------|----------------------------------------------|
| tasks          | List[Task] | In-memory list of all tasks                  |
| next_id        | int        | Counter for next task ID (starts at 1)       |

**Methods**:

| Method                  | Parameters              | Returns        | Description                        |
|-------------------------|-------------------------|----------------|------------------------------------|
| add_task()              | description: str        | Task           | Create new task with auto ID       |
| get_all_tasks()         | None                    | List[Task]     | Return all tasks                   |
| get_task_by_id()        | id: int                 | Task \| None   | Find task by ID                    |
| complete_task()         | id: int                 | bool           | Mark task complete, return success |
| delete_task()           | id: int                 | bool           | Remove task, return success        |

**Python Implementation**:
```python
class TaskManager:
    def __init__(self):
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Create and store a new task"""
        task = Task(id=self.next_id, description=description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks"""
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Find task by ID, return None if not found"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> bool:
        """Mark task as complete, return True if found"""
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Remove task, return True if found"""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False
```

## Relationships

Phase 0 has no relationships between entities (single entity type).

**Future Phases** (out of scope for Phase 0):
- Phase I: Task → User (ownership)
- Phase IV: Task → Tag (many-to-many categorization)
- Phase IV: Task → Task (parent-child for subtasks)

## Storage Strategy

### In-Memory Implementation

**Data Structure**: Python list (`List[Task]`)

**Rationale**:
- Simple, built-in, requires no imports
- Preserves insertion order (tasks listed in creation order)
- Efficient for <1000 tasks (spec requirement)
- Easy to iterate, search, modify

**Operations Complexity**:
- Add task: O(1) - append to list
- List all tasks: O(n) - iterate list
- Find by ID: O(n) - linear search (acceptable for n<1000)
- Delete by ID: O(n) - search + remove
- Complete by ID: O(n) - search + modify

**ID Generation**:
- Simple counter starting at 1
- Increment after each task creation
- IDs NOT reused (even after deletion)
- Counter persists for session duration only

**Memory Usage**:
- Task object: ~100 bytes (Python overhead + attributes)
- 1000 tasks: ~100KB RAM (negligible)
- No memory management needed for Phase 0

### Future Storage Evolution

**Phase I** (Persistence):
- Migrate to SQLite database
- TaskManager becomes database adapter
- Same interface, different implementation

**Phase II+** (Scale):
- Migrate to PostgreSQL
- Add indexing on ID, user_id, created_at
- Same TaskManager interface preserved

## Validation & Constraints

### Task Description Validation

**Rules** (from spec FR-012, FR-013):
1. Trim leading/trailing whitespace
2. Reject if empty after trimming
3. Reject if >500 characters after trimming
4. Accept all printable characters (no sanitization needed for console)

**Implementation**:
```python
def validate_description(desc: str) -> str:
    """Validate and normalize task description"""
    cleaned = desc.strip()
    if not cleaned:
        raise ValueError("Error: Task description cannot be empty")
    if len(cleaned) > 500:
        raise ValueError("Error: Task description cannot exceed 500 characters")
    return cleaned
```

### Task ID Validation

**Rules** (from spec FR-008):
1. Must be positive integer
2. Must exist in task list
3. Used for complete and delete commands

**Implementation**:
```python
def validate_task_id(task_id_str: str, task_manager: TaskManager) -> int:
    """Validate task ID from user input"""
    try:
        task_id = int(task_id_str)
    except ValueError:
        raise ValueError(f"Error: Invalid task ID '{task_id_str}'. Must be a number.")

    if task_id < 1:
        raise ValueError(f"Error: Invalid task ID {task_id}. Must be positive.")

    if not task_manager.get_task_by_id(task_id):
        raise ValueError(f"Error: Task {task_id} not found")

    return task_id
```

## Display Formatting

### Task List Display

**Format** (from spec Command Reference):
```
Your tasks:
1. [ ] Buy groceries
2. [✓] Complete project report
3. [ ] Call dentist
```

**Rules**:
- One task per line
- Format: `<id>. <status> <description>`
- Status: `[ ]` for pending, `[✓]` for completed
- Description truncated to 100 chars with "..." if longer
- Empty list: "No tasks yet. Use 'add <description>' to create your first task."

### Individual Task Display

**Format** (used in confirmation messages):
```
Task added: Buy groceries
Task completed: Buy groceries
Task deleted: Buy groceries
```

**Rules**:
- Show only description (not ID or status)
- Use original description (not truncated)

## Data Integrity

### Consistency Rules

**During Session**:
- Task IDs are unique and immutable
- Task IDs never reused (even after deletion)
- Completed status can only transition False→True (no "uncomplete")
- Task list maintains insertion order

**No Persistence**:
- All data lost when app exits (spec A-004)
- No state carried between sessions
- No need for data migration or versioning in Phase 0

### Concurrency

**Not Applicable** (spec A-002):
- Single-user, single-session only
- No concurrent access to task list
- No locking or synchronization needed

**Future Phases**:
- Phase II: Add locking for multi-user web API
- Phase IV: Add optimistic concurrency control

## Summary

Phase 0 data model is intentionally simple:
- ✅ Single entity (Task) with 3 attributes
- ✅ In-memory storage (Python list)
- ✅ Simple validation rules
- ✅ No relationships or complex state
- ✅ Designed for easy migration to database in Phase I

**Status**: Data model complete and ready for contract definition
