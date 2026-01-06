# Implementation Plan: Phase I - Console App

**Feature**: Console App
**Phase**: Phase I
**Status**: Ready for Implementation
**Created**: 2026-01-05

## 1. Scope and Dependencies

### In Scope
- Task CRUD operations (Create, Read, Update, Delete)
- Task status management (pending/completed)
- Interactive CLI menu system
- In-memory task storage
- Input validation and error handling
- Help command and user guidance
- Graceful exit handling

### Out of Scope
- Data persistence (tasks lost on exit - by design for Phase I)
- Database integration (reserved for Phase II)
- User authentication (single-user application)
- Task filtering, sorting, searching
- Task priorities, due dates, categories
- Undo/redo functionality
- Concurrent access

### External Dependencies
- Python 3.13+ (standard library only - no external packages)
- None (pure Python implementation)

## 2. Architecture Overview

### Project Structure

```
Todo-App/
├── src/
│   ├── main.py              # Entry point, CLI menu loop
│   ├── task_model.py        # Task entity class
│   ├── task_store.py        # In-memory storage manager
│   ├── cli.py               # CLI interface and command handlers
│   └── utils.py             # Validation and formatting utilities
├── specs/
│   └── console-app/
│       ├── spec.md          # Feature specification
│       └── plan.md          # This implementation plan
└── tests/                   # Unit tests (optional for Phase I)
    ├── test_task_model.py
    ├── test_task_store.py
    └── test_cli.py
```

### Architecture Pattern: MVC (Model-View-Controller)

```
┌─────────────────┐
│   CLI (View)    │  ← Interactive menu, user input/output
│     cli.py      │
└────────┬────────┘
         │ Commands
         ↓
┌─────────────────┐
│ TaskStore       │  ← Business logic, storage management
│   (Controller)  │
│  task_store.py  │
└────────┬────────┘
         │ Operations
         ↓
┌─────────────────┐
│    Task         │  ← Data model, entity definition
│    (Model)      │
│  task_model.py  │
└─────────────────┘
```

### Component Interactions

1. **User Input Flow**:
   - User enters menu option (1-9)
   - CLI validates input and routes to handler
   - Handler calls TaskStore operation
   - TaskStore modifies Task model
   - CLI displays result and returns to menu

2. **Error Handling Flow**:
   - Validation occurs at CLI layer for user input
   - Validation occurs at TaskStore layer for business rules
   - Error messages flow back through CLI to user
   - Application state remains consistent (no partial operations)

## 3. Key Design Decisions and Rationale

### Decision 1: Storage Strategy

**Options Considered**:
1. Python list with linear search
2. Python dictionary with integer keys
3. Object with internal list and ID tracking
4. Database (SQLite)

**Decision**: Python dictionary with integer keys (Option 2)

**Rationale**:
- O(1) lookup time for task retrieval by ID
- Simple implementation with no external dependencies
- Easy to maintain and debug
- Memory efficient for Phase I scale (hundreds of tasks)

**Implementation**:
```python
class TaskStore:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
```

### Decision 2: CLI Framework

**Options Considered**:
1. Built-in `input()` and `print()`
2. Click (external package)
3. Argparse (standard library)
4. Typer (external package)

**Decision**: Built-in `input()` and `print()` (Option 1)

**Rationale**:
- Zero dependencies (meets Phase I requirement)
- Simple and straightforward for menu-based CLI
- Full control over user experience
- Easy to understand and maintain

**Trade-off**: Less feature-rich than Click/Typer but sufficient for requirements

### Decision 3: Task Model Design

**Options Considered**:
1. Python dataclass
2. Python namedtuple
3. Plain Python class with `__init__`
4. Pydantic model (external package)

**Decision**: Python dataclass (Option 1)

**Rationale**:
- Automatic `__init__`, `__repr__`, equality methods
- Type hints support
- Python 3.13+ native feature
- No external dependencies

**Implementation**:
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Task:
    id: int
    title: str
    description: str
    status: str = "pending"
    created_at: str = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().isoformat()
```

### Decision 4: ID Generation Strategy

**Options Considered**:
1. UUID string (universally unique)
2. Auto-incrementing integer
3. Timestamp-based ID
4. Hash of title + timestamp

**Decision**: Auto-incrementing integer (Option 2)

**Rationale**:
- Simple and user-friendly (easy to remember and type)
- Predictable and sequential
- Easy to display in lists
- No collision risk in single-user Phase I
- Aligns with spec requirement (FR-011)

**Implementation**:
```python
def _generate_id(self) -> int:
    task_id = self._next_id
    self._next_id += 1
    return task_id
```

### Decision 5: Input Validation Strategy

**Options Considered**:
1. Separate validation functions in utils.py
2. Validation embedded in TaskStore methods
3. Validation in CLI handlers only
4. Pydantic validation (external package)

**Decision**: Separate validation functions in utils.py (Option 1)

**Rationale**:
- Reusable across CLI and direct API calls
- Easy to test in isolation
- Separation of concerns (validation logic separate from business logic)
- DRY principle - no duplication

**Implementation**:
```python
# utils.py
def validate_title(title: str) -> tuple[bool, str]:
    """Validate task title. Returns (is_valid, error_message)."""
    if not title or title.isspace():
        return False, "Task title cannot be empty."
    if len(title) > 500:
        return False, "Title too long. Maximum 500 characters allowed."
    return True, ""

def validate_description(description: str) -> tuple[bool, str]:
    """Validate task description. Returns (is_valid, error_message)."""
    if len(description) > 2000:
        return False, "Description too long. Maximum 2000 characters allowed."
    return True, ""

def validate_task_id(task_id_str: str) -> tuple[int | None, str]:
    """Validate and parse task ID. Returns (id, error_message)."""
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            return None, "Task ID must be a positive integer."
        return task_id, ""
    except ValueError:
        return None, "Invalid input. Please enter a number."
```

## 4. Data Model Design

### Task Entity

```python
from dataclasses import dataclass
from datetime import datetime
from typing import Literal

@dataclass
class Task:
    """Represents a todo task in the console application."""
    id: int
    title: str
    description: str
    status: Literal["pending", "completed"]
    created_at: str

    def __post_init__(self):
        """Validate status is valid enum value."""
        if self.status not in ["pending", "completed"]:
            raise ValueError(f"Invalid status: {self.status}")

    def get_status_indicator(self) -> str:
        """Get status indicator symbol."""
        return "✓" if self.status == "completed" else "○"

    def is_complete(self) -> bool:
        """Check if task is completed."""
        return self.status == "completed"

    def mark_complete(self) -> None:
        """Mark task as completed."""
        self.status = "completed"

    def mark_incomplete(self) -> None:
        """Mark task as pending."""
        self.status = "pending"
```

### TaskStore Class

```python
from typing import Dict, List, Optional

class TaskStore:
    """In-memory storage manager for tasks."""

    def __init__(self):
        """Initialize empty task storage."""
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task and return it."""
        task_id = self._next_id
        self._next_id += 1
        task = Task(
            id=task_id,
            title=title,
            description=description,
            status="pending"
        )
        self._tasks[task_id] = task
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get task by ID. Returns None if not found."""
        return self._tasks.get(task_id)

    def update_task(self, task_id: int, title: str = None, description: str = None) -> bool:
        """Update task title and/or description. Returns True if updated."""
        task = self._tasks.get(task_id)
        if not task:
            return False

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID. Returns True if deleted."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> bool:
        """Mark task as completed. Returns True if marked."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def mark_incomplete(self, task_id: int) -> bool:
        """Mark task as pending. Returns True if marked."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False

    def list_tasks(self) -> List[Task]:
        """Return all tasks sorted by creation order."""
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def clear_all(self) -> None:
        """Clear all tasks and reset ID counter."""
        self._tasks.clear()
        self._next_id = 1

    def is_empty(self) -> bool:
        """Check if no tasks exist."""
        return len(self._tasks) == 0

    def count(self) -> int:
        """Return total number of tasks."""
        return len(self._tasks)
```

## 5. Interface Specifications

### CLI Menu Interface

**Menu Display Format**:
```
=== Todo Console App ===
1. Create Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Help
8. Clear Tasks
9. Exit

Enter your choice (1-9):
```

### Command Interfaces

#### Command 1: Create Task

**Input Flow**:
1. Display: "Enter task title:"
2. User inputs title
3. Validate title (non-empty, max 500 chars)
4. If invalid: Display error and return to menu
5. Display: "Enter task description (optional, press Enter to skip):"
6. User inputs description
7. Validate description (max 2000 chars)
8. If invalid: Display error and return to menu
9. Create task via TaskStore
10. Display: "✓ Task created successfully! ID: {id}"
11. Pause briefly and return to menu

#### Command 2: View All Tasks

**Input Flow**:
1. Check if tasks exist
2. If empty: Display "No tasks found. Create your first task to get started!"
3. If tasks exist: Display formatted list

**Task Display Format**:
```
=== Your Tasks ===

[ID: 1] ✓ Buy groceries
        Created: 2026-01-05T14:30:45
        Description: Milk, bread, eggs, and vegetables

[ID: 2] ○ Complete project
        Created: 2026-01-05T15:45:30
        Description: Submit final report by Friday

Total tasks: 2 (1 completed, 1 pending)
```

#### Command 3: Update Task

**Input Flow**:
1. Display: "Enter task ID to update:"
2. User inputs ID
3. Validate ID is numeric and positive
4. Check if task exists in TaskStore
5. If not found: Display "Task not found with ID: {id}"
6. Display: "Enter new title (press Enter to keep current):"
7. User inputs title or presses Enter
8. If title provided: Validate and update
9. Display: "Enter new description (press Enter to keep current):"
10. User inputs description or presses Enter
11. If description provided: Validate and update
12. Display: "✓ Task updated successfully!"
13. Return to menu

#### Command 4: Delete Task

**Input Flow**:
1. Display: "Enter task ID to delete:"
2. User inputs ID
3. Validate ID is numeric and positive
4. Check if task exists in TaskStore
5. If not found: Display "Task not found with ID: {id}"
6. Display: "Are you sure you want to delete task {id}? (y/n):"
7. User confirms or cancels
8. Delete via TaskStore
9. Display: "✓ Task deleted successfully!"
10. Return to menu

#### Command 5: Mark Complete

**Input Flow**:
1. Display: "Enter task ID to mark as complete:"
2. User inputs ID
3. Validate ID is numeric and positive
4. Check if task exists in TaskStore
5. If not found: Display "Task not found with ID: {id}"
6. Mark complete via TaskStore
7. Display: "✓ Task marked as complete!"
8. Return to menu

#### Command 6: Mark Incomplete

**Input Flow**:
1. Display: "Enter task ID to mark as incomplete:"
2. User inputs ID
3. Validate ID is numeric and positive
4. Check if task exists in TaskStore
5. If not found: Display "Task not found with ID: {id}"
6. Mark incomplete via TaskStore
7. Display: "✓ Task marked as incomplete!"
8. Return to menu

#### Command 7: Help

**Display Format**:
```
=== Todo App Help ===

Task Management:
  1. Create Task      - Add a new task with title and optional description
  2. View All Tasks   - Display all tasks with status indicators
  3. Update Task      - Update title and/or description of existing task
  4. Delete Task      - Remove a task from your list

Status Management:
  5. Mark Complete    - Mark a task as completed
  6. Mark Incomplete  - Mark a task as pending (reactivate)

System:
  7. Help             - Display this help menu
  8. Clear Tasks      - Remove all tasks and reset
  9. Exit             - Exit the application

Task IDs: Auto-incrementing integers (1, 2, 3, ...)
Status: ✓ = completed, ○ = pending
```

#### Command 8: Clear Tasks

**Input Flow**:
1. Display: "Are you sure you want to delete ALL tasks? This cannot be undone. (y/n):"
2. User confirms or cancels
3. If confirmed: Clear all via TaskStore
4. Display: "✓ All tasks cleared!"
5. Return to menu

#### Command 9: Exit

**Input Flow**:
1. Display: "Goodbye!"
2. Exit application (sys.exit(0))

### Error Messages

| Error Condition | Message |
|-----------------|---------|
| Invalid menu option (non-numeric) | "Invalid input. Please enter a number." |
| Invalid menu option (out of range) | "Invalid option. Please enter a number between 1 and 9." |
| Empty task title | "Task title cannot be empty." |
| Title too long | "Title too long. Maximum 500 characters allowed." |
| Description too long | "Description too long. Maximum 2000 characters allowed." |
| Invalid task ID (non-numeric) | "Invalid input. Please enter a number." |
| Invalid task ID (non-positive) | "Task ID must be a positive integer." |
| Task not found | "Task not found with ID: {id}" |
| Update validation error | "Update failed: {error_message}" |
| Unexpected error | "An unexpected error occurred: {error}" |

## 6. Non-Functional Requirements

### Performance

- **NFR-001: Startup Time** < 1 second
  - Minimal imports (only standard library)
  - No heavy initialization
  - Achievable with pure Python

- **NFR-002: Menu Response Time** < 100ms (excluding user input)
  - Dictionary lookups are O(1)
  - String operations are minimal
  - No blocking operations

- **NFR-003: Task List Display** < 2 seconds for 100 tasks
  - Sorted by ID (O(n log n) but n is small)
  - String formatting overhead is minimal
  - 100 tasks = well within 2 seconds

- **NFR-004: CRUD Operations** Instant perception
  - All operations are in-memory
  - No disk I/O or network calls
  - User experiences immediate response

### Error Handling

**Strategy**: Try-catch around all user-facing operations

**Implementation Pattern**:
```python
def handle_create_task(store: TaskStore):
    """Handle task creation with error handling."""
    try:
        title = input("Enter task title: ").strip()
        is_valid, error = validate_title(title)
        if not is_valid:
            print(f"✗ {error}")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        is_valid, error = validate_description(description)
        if not is_valid:
            print(f"✗ {error}")
            return

        task = store.add_task(title, description)
        print(f"✓ Task created successfully! ID: {task.id}")

    except Exception as e:
        print(f"✗ An unexpected error occurred: {e}")
```

**Keyboard Interrupt Handling**:
```python
def main():
    """Main application loop."""
    store = TaskStore()

    try:
        while True:
            display_menu()
            choice = input("\nEnter your choice (1-9): ").strip()
            handle_menu_choice(choice, store)

    except KeyboardInterrupt:
        print("\nGoodbye!")
        sys.exit(0)
```

### Code Quality

**Standards**:
- Follow PEP 8 style guide
- Use type hints for function signatures
- Docstrings for all public functions
- Maximum line length: 100 characters (project standard)
- Meaningful variable and function names
- Single Responsibility Principle (SRP)

**Organization**:
- Each file has single responsibility
- Functions are short and focused
- No code duplication (DRY)
- Clear separation of concerns

## 7. Implementation Strategy

### Phase 1: Core Models (Task and TaskStore)

**Deliverable**: Data models with full CRUD operations

**Steps**:
1. Create `src/task_model.py`
   - Implement Task dataclass
   - Add helper methods (get_status_indicator, mark_complete, etc.)
   - Test with sample task creation

2. Create `src/task_store.py`
   - Implement TaskStore class with dictionary storage
   - Implement all CRUD methods
   - Test with manual Python REPL

3. Verify: Can create, retrieve, update, delete tasks programmatically

**Validation**:
- ✓ Task objects can be created with correct attributes
- ✓ TaskStore maintains unique, auto-incrementing IDs
- ✓ All CRUD operations return correct results
- ✓ Dictionary lookups work correctly

---

### Phase 2: CLI Framework

**Deliverable**: Menu system with input validation

**Steps**:
1. Create `src/cli.py`
   - Implement display_menu() function
   - Implement handle_menu_choice() function
   - Add numeric input validation

2. Update `src/main.py`
   - Import CLI components
   - Create main() loop
   - Add KeyboardInterrupt handling

3. Verify: Menu displays, accepts valid/invalid input, exits cleanly

**Validation**:
- ✓ Menu displays all 9 options
- ✓ Valid options (1-9) are accepted
- ✓ Invalid options (0, 10, letters) show error
- ✓ Exit option (9) terminates application
- ✓ Ctrl+C shows "Goodbye!" and exits

---

### Phase 3: Command Handlers - Create and View

**Deliverable**: Task creation and list viewing

**Steps**:
1. Implement handle_create_task()
   - Title input with validation
   - Description input (optional)
   - Call TaskStore.add_task()
   - Display success message

2. Implement handle_view_tasks()
   - Check if store is empty
   - Format and display task list
   - Show total count

3. Verify: Can create tasks and view them in list

**Validation**:
- ✓ Task creation validates title (non-empty, max 500)
- ✓ Task creation validates description (max 2000)
- ✓ Task appears in list with correct format
- ✓ Empty list shows friendly message
- ✓ Status indicator displays correctly (✓/○)

---

### Phase 4: Command Handlers - Update and Delete

**Deliverable**: Task modification and removal

**Steps**:
1. Implement handle_update_task()
   - ID input and validation
   - Title input (optional, keep current)
   - Description input (optional, keep current)
   - Call TaskStore.update_task()
   - Handle "task not found" error

2. Implement handle_delete_task()
   - ID input and validation
   - Confirmation prompt (y/n)
   - Call TaskStore.delete_task()
   - Handle "task not found" error

3. Verify: Can update and delete tasks

**Validation**:
- ✓ Update modifies only provided fields
- ✓ Update shows error for non-existent ID
- ✓ Update validates new title (non-empty, max 500)
- ✓ Delete requires confirmation
- ✓ Delete shows error for non-existent ID
- ✓ Deleted task no longer appears in list

---

### Phase 5: Command Handlers - Status Management

**Deliverable**: Task completion status toggling

**Steps**:
1. Implement handle_mark_complete()
   - ID input and validation
   - Call TaskStore.mark_complete()
   - Display success message

2. Implement handle_mark_incomplete()
   - ID input and validation
   - Call TaskStore.mark_incomplete()
   - Display success message

3. Verify: Can mark tasks complete/incomplete

**Validation**:
- ✓ Complete changes status from pending to completed
- ✓ Incomplete changes status from completed to pending
- ✓ Complete on completed task (idempotent)
- ✓ Incomplete on pending task (idempotent)
- ✓ Shows error for non-existent ID
- ✓ Status indicator updates correctly in list view

---

### Phase 6: Utility Functions

**Deliverable**: Validation and formatting utilities

**Steps**:
1. Create `src/utils.py`
   - Implement validate_title()
   - Implement validate_description()
   - Implement validate_task_id()
   - Implement format_task_display()

2. Refactor command handlers to use utilities

3. Verify: Validation works consistently across all handlers

**Validation**:
- ✓ Title validation rejects empty strings
- ✓ Title validation rejects whitespace-only strings
- ✓ Title validation rejects >500 chars
- ✓ Description validation rejects >2000 chars
- ✓ ID validation rejects non-numeric input
- ✓ ID validation rejects non-positive integers
- ✓ Error messages are clear and actionable

---

### Phase 7: Help and Clear Commands

**Deliverable**: Help documentation and bulk operations

**Steps**:
1. Implement handle_help()
   - Display formatted help menu
   - Group commands by category

2. Implement handle_clear_tasks()
   - Confirmation prompt (y/n)
   - Call TaskStore.clear_all()
   - Display success message

3. Verify: Help displays correctly, clear works with confirmation

**Validation**:
- ✓ Help shows all 9 commands
- ✓ Help groups commands logically
- ✓ Clear requires confirmation
- ✓ Clear removes all tasks
- ✓ Clear resets ID counter
- ✓ Cancel clear with "n" preserves tasks

---

### Phase 8: Polish and Refinement

**Deliverable**: Refined user experience

**Steps**:
1. Review all error messages for clarity
2. Add spacing and separators for readability
3. Test all edge cases from spec
4. Add subtle pauses after operations for readability
5. Ensure consistent formatting across all displays

6. Test all user stories from spec:
   - Create task with title only
   - Create task with title and description
   - View multiple tasks
   - Update task title
   - Update task description
   - Update both title and description
   - Delete task
   - Mark complete
   - Mark incomplete
   - Help command
   - Clear tasks
   - Exit

**Validation**:
- ✓ All 8 user stories pass
- ✓ All 20 functional requirements met
- ✓ All 10 success criteria achieved
- ✓ All edge cases handled gracefully

---

## 8. Risk Analysis

### Risk 1: Data Loss on Application Restart

**Probability**: High (100% - by design for Phase I)

**Impact**: Low (expected behavior for Phase I prototype)

**Mitigation**:
- Document clearly in README that data is not persistent
- Add warning message on startup (optional)
- This is acceptable for Phase I - persistence comes in Phase II

**Kill Switch**: Not applicable (expected behavior)

---

### Risk 2: Invalid User Input Crashes Application

**Probability**: Medium (possible if validation incomplete)

**Impact**: High (poor user experience, loss of trust)

**Mitigation**:
- Comprehensive input validation at CLI layer
- Try-catch blocks around all user operations
- Test all edge cases with manual testing (`/console-test` skill)
- Never trust user input without validation

**Kill Switch**: Graceful degradation with error messages

---

### Risk 3: Unicode Display Issues

**Probability**: Low (modern terminals handle Unicode well)

**Impact**: Medium (some users may see broken characters)

**Mitigation**:
- Use Python 3.13+ which has excellent Unicode support
- Test with various Unicode characters (emojis, Chinese, Arabic)
- Document terminal requirements in README
- Use standard Unicode symbols (✓, ○) that are widely supported

**Kill Switch**: Fallback to ASCII symbols if needed (X, O)

---

### Risk 4: Memory Exhaustion with Too Many Tasks

**Probability**: Very Low (Phase I scale is small)

**Impact**: Low (users unlikely to create >10,000 tasks in CLI)

**Mitigation**:
- In-memory storage is sufficient for Phase I (hundreds of tasks)
- Add task count limit (e.g., 1000) with warning if needed
- Database in Phase II solves this for production

**Kill Switch**: Add limit check before task creation

---

### Risk 5: ID Counter Overflow

**Probability**: Extremely Low (Python integers have no max)

**Impact**: Negligible (would take years to overflow)

**Mitigation**:
- Python integers are arbitrary precision (no maximum)
- Not a practical concern for Phase I
- Consider UUID or larger IDs in future phases

**Kill Switch**: Not applicable

---

## 9. Implementation Checklist

### Core Models
- [ ] Create `src/task_model.py` with Task dataclass
- [ ] Add `get_status_indicator()` method
- [ ] Add `is_complete()` method
- [ ] Add `mark_complete()` method
- [ ] Add `mark_incomplete()` method
- [ ] Create `src/task_store.py` with TaskStore class
- [ ] Implement `__init__()` with dictionary storage
- [ ] Implement `_generate_id()` helper
- [ ] Implement `add_task(title, description)`
- [ ] Implement `get_task(id)` with optional return
- [ ] Implement `update_task(id, title, description)`
- [ ] Implement `delete_task(id)` with bool return
- [ ] Implement `mark_complete(id)` with bool return
- [ ] Implement `mark_incomplete(id)` with bool return
- [ ] Implement `list_tasks()` sorted by ID
- [ ] Implement `clear_all()` with ID reset
- [ ] Implement `is_empty()` helper
- [ ] Implement `count()` helper
- [ ] Test all Task methods in REPL
- [ ] Test all TaskStore methods in REPL

### CLI Framework
- [ ] Create `src/cli.py`
- [ ] Implement `display_menu()` function
- [ ] Implement `handle_menu_choice(choice, store)` router
- [ ] Add numeric input validation (1-9 range)
- [ ] Add error handling for invalid input
- [ ] Create `src/main.py` entry point
- [ ] Implement `main()` function with loop
- [ ] Add KeyboardInterrupt handler
- [ ] Add sys.exit(0) on exit
- [ ] Test menu display
- [ ] Test valid option (1-9)
- [ ] Test invalid option (0, 10)
- [ ] Test non-numeric input (letters, symbols)
- [ ] Test Exit option (9)
- [ ] Test Ctrl+C interrupt

### Command Handlers - Create and View
- [ ] Implement `handle_create_task(store)`
- [ ] Add title input prompt
- [ ] Add title validation (non-empty, max 500)
- [ ] Add description input prompt (optional)
- [ ] Add description validation (max 2000)
- [ ] Call `store.add_task()`
- [ ] Display success message with ID
- [ ] Implement `handle_view_tasks(store)`
- [ ] Check if store is empty
- [ ] Format and display task list
- [ ] Show status indicators (✓/○)
- [ ] Show created timestamps
- [ ] Show total count
- [ ] Test create task with title only
- [ ] Test create task with title and description
- [ ] Test create with empty title (should fail)
- [ ] Test create with long title (>500)
- [ ] Test create with long description (>2000)
- [ ] Test view with empty list
- [ ] Test view with multiple tasks
- [ ] Test task display formatting

### Command Handlers - Update and Delete
- [ ] Implement `handle_update_task(store)`
- [ ] Add ID input prompt
- [ ] Add ID validation (numeric, positive)
- [ ] Check if task exists
- [ ] Add new title input (optional)
- [ ] Add new title validation
- [ ] Add new description input (optional)
- [ ] Add new description validation
- [ ] Call `store.update_task()`
- [ ] Display success or error message
- [ ] Implement `handle_delete_task(store)`
- [ ] Add ID input prompt
- [ ] Add ID validation
- [ ] Check if task exists
- [ ] Add confirmation prompt (y/n)
- [ ] Call `store.delete_task()`
- [ ] Display success or error message
- [ ] Test update with title only
- [ ] Test update with description only
- [ ] Test update with both
- [ ] Test update non-existent ID
- [ ] Test update with empty title (should fail)
- [ ] Test delete existing task
- [ ] Test delete non-existent ID
- [ ] Test delete cancel (n)
- [ ] Test delete confirm (y)

### Command Handlers - Status Management
- [ ] Implement `handle_mark_complete(store)`
- [ ] Add ID input prompt
- [ ] Add ID validation
- [ ] Check if task exists
- [ ] Call `store.mark_complete()`
- [ ] Display success or error message
- [ ] Implement `handle_mark_incomplete(store)`
- [ ] Add ID input prompt
- [ ] Add ID validation
- [ ] Check if task exists
- [ ] Call `store.mark_incomplete()`
- [ ] Display success or error message
- [ ] Test mark pending -> complete
- [ ] Test mark complete -> incomplete
- [ ] Test mark complete on complete (idempotent)
- [ ] Test mark incomplete on pending (idempotent)
- [ ] Test mark non-existent ID

### Utility Functions
- [ ] Create `src/utils.py`
- [ ] Implement `validate_title(title)` returning (bool, str)
- [ ] Test title validation with empty string
- [ ] Test title validation with whitespace only
- [ ] Test title validation with valid string
- [ ] Test title validation with >500 chars
- [ ] Implement `validate_description(desc)` returning (bool, str)
- [ ] Test description validation with valid string
- [ ] Test description validation with >2000 chars
- [ ] Implement `validate_task_id(id_str)` returning (int|None, str)
- [ ] Test ID validation with valid number
- [ ] Test ID validation with letters
- [ ] Test ID validation with zero
- [ ] Test ID validation with negative number
- [ ] Implement `format_task_display(task)` returning str
- [ ] Test task formatting with description
- [ ] Test task formatting without description
- [ ] Refactor handlers to use validation functions
- [ ] Remove duplicate validation code

### Help and Clear Commands
- [ ] Implement `handle_help()`
- [ ] Format help text with sections
- [ ] Group commands by category
- [ ] Add command descriptions
- [ ] Add syntax examples
- [ ] Implement `handle_clear_tasks(store)`
- [ ] Add confirmation prompt (y/n)
- [ ] Call `store.clear_all()`
- [ ] Display success message
- [ ] Test help command display
- [ ] Test clear with confirm (y)
- [ ] Test clear with cancel (n)
- [ ] Test clear removes all tasks
- [ ] Test clear resets ID counter

### Polish and Edge Cases
- [ ] Review all error messages for clarity
- [ ] Ensure consistent error message format
- [ ] Add spacing and separators to displays
- [ ] Test Unicode characters in titles (emojis, Chinese, Arabic)
- [ ] Test very long title (500 chars)
- [ ] Test very long description (2000 chars)
- [ ] Test rapid consecutive operations
- [ ] Test creating 50+ tasks
- [ ] Test viewing 50+ tasks
- [ ] Test delete from single task
- [ ] Test delete from empty list
- [ ] Test mark complete/incomplete edge cases
- [ ] Run through all 8 user stories
- [ ] Verify all 20 functional requirements
- [ ] Verify all 10 success criteria
- [ ] Test in WSL 2 (if on Windows)
- [ ] Test on different terminals (cmd, PowerShell, Bash)

### Documentation and Testing
- [ ] Create or update README.md
- [ ] Document prerequisites (Python 3.13+)
- [ ] Document installation steps
- [ ] Document usage instructions
- [ ] Document WSL 2 setup for Windows
- [ ] Document available commands
- [ ] Add examples in README
- [ ] Run `/console-test` skill for manual testing
- [ ] Document known limitations (Phase I)
- [ ] Document future phases

---

## 10. Success Validation

### Acceptance Criteria Summary

After implementation, the application should satisfy all these conditions:

- [ ] Application starts in under 1 second (NFR-001)
- [ ] Menu response time is under 100ms (NFR-002)
- [ ] Task list displays in under 2 seconds for 50 tasks (NFR-003)
- [ ] User can create a task in under 10 seconds (SC-001)
- [ ] User can view 50 tasks in under 2 seconds (SC-002)
- [ ] 100% success rate for primary actions on first attempt (SC-003)
- [ ] All validation errors provide clear messages (SC-004)
- [ ] Application handles empty list gracefully (SC-005)
- [ ] Application terminates cleanly on exit (SC-009)
- [ ] All Unicode content displays correctly (SC-008)
- [ ] Application never crashes due to invalid input (NFR-004)
- [ ] All 8 user stories pass acceptance scenarios
- [ ] All 20 functional requirements are met
- [ ] Code follows PEP 8 style guide (NFR-001)

### Test Execution

Run the following test scenarios manually:

1. **Basic Workflow**:
   - Start app
   - Create task "Buy groceries"
   - Create task "Complete project" with description
   - View all tasks
   - Mark first task as complete
   - Update second task title
   - View all tasks
   - Delete first task
   - View all tasks
   - Exit
   - Verify clean exit

2. **Error Handling**:
   - Create task with empty title (should fail)
   - Create task with whitespace title (should fail)
   - Update non-existent task ID (should fail)
   - Delete non-existent task ID (should fail)
   - Mark complete non-existent task ID (should fail)
   - Enter invalid menu option (should show error)
   - Enter non-numeric menu input (should show error)

3. **Edge Cases**:
   - Create task with 500 character title
   - Create task with 2000 character description
   - Create task with emojis 🎉✨
   - Create task with Chinese characters 完成
   - Create 50 tasks and view list
   - Clear all tasks with confirmation
   - Interrupt with Ctrl+C during operation

---

## 11. Next Steps

After implementation plan approval:

1. **Generate Tasks**: Use `/sp.tasks console-app` to create detailed, testable implementation tasks
2. **Implement**: Execute tasks via `/sp.implement console-app` or implement manually
3. **Test**: Run `/console-test` skill for manual validation
4. **Document**: Update README with usage instructions
5. **Deploy**: No deployment for Phase I (local CLI only)
6. **Commit**: Use `/git-commit` to save changes to GitHub
7. **Next Phase**: Begin planning for Phase II (Web Application)

---

**Plan Version**: 1.0.0
**Status**: Ready for Implementation
**Created**: 2026-01-05
**Author**: Claude (Spec-Driven Development)
**Based on**: `specs/console-app/spec.md`
