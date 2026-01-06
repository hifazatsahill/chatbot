# Feature Specification: Phase I - Console App

**Feature Branch**: `001-console-app`
**Created**: 2026-01-05
**Status**: Draft
**Input**: User description: "Generate comprehensive specifications for Phase I: Console App features for the Todo Hackathon project"

## User Scenarios & Testing

### User Story 1 - Basic Task Creation (Priority: P1)

As a CLI user, I want to create tasks with titles and optional descriptions so that I can manage my todo list through a command-line interface.

**Why this priority**: This is the foundational feature that enables all other functionality. Without task creation, there is no application to use.

**Independent Test**: Can be fully tested by running the CLI, creating a single task, and verifying it appears in the task list. Delivers immediate value as a basic task tracker.

**Acceptance Scenarios**:

1. **Given** the application is running and no tasks exist, **When** user creates a task with title "Buy groceries" and no description, **Then** a new task is created with ID 1, title "Buy groceries", empty description, status "pending", and a timestamp.
2. **Given** the application is running, **When** user creates a task with title "Complete project" and description "Submit final report by Friday", **Then** the task is stored with both title and description populated.
3. **Given** the application is running, **When** user creates a task with an empty title, **Then** the system displays an error message "Task title cannot be empty" and returns to the main menu without creating a task.
4. **Given** the application is running, **When** user creates a task with a title containing only whitespace, **Then** the system displays an error message "Task title cannot be empty" and returns to the main menu.

---

### User Story 2 - View All Tasks (Priority: P1)

As a CLI user, I want to view all my tasks with status indicators so that I can see my complete task list at a glance.

**Why this priority**: Task visibility is essential for task management. Without viewing capabilities, created tasks cannot be reviewed or acted upon.

**Independent Test**: Can be fully tested by creating multiple tasks and verifying they all appear in the task list with correct formatting and status indicators. Delivers immediate value as a task tracker.

**Acceptance Scenarios**:

1. **Given** three tasks exist (one completed, two pending), **When** user views all tasks, **Then** all three tasks are displayed with their IDs, titles, descriptions, status indicators (✓ for completed, ○ for pending), and creation timestamps.
2. **Given** no tasks exist, **When** user views all tasks, **Then** the system displays a message "No tasks found. Create your first task to get started!"
3. **Given** ten tasks exist, **When** user views all tasks, **Then** all tasks are displayed in a readable format without truncation or scrolling issues.
4. **Given** tasks exist with long titles (100+ characters), **When** user views all tasks, **Then** titles are displayed without breaking formatting or causing layout issues.

---

### User Story 3 - Update Existing Task (Priority: P1)

As a CLI user, I want to update task titles and descriptions so that I can modify tasks as requirements change.

**Why this priority**: Task modification is a core requirement for any task management system. Without updates, users cannot correct mistakes or adapt tasks to changing needs.

**Independent Test**: Can be fully tested by creating a task, updating its title/description, and verifying the changes persist. Delivers value as a flexible task manager.

**Acceptance Scenarios**:

1. **Given** a task with ID 1 exists with title "Old title", **When** user updates the title to "New title", **Then** the task title is changed to "New title" while preserving the original ID, description, status, and timestamp.
2. **Given** a task with ID 1 exists, **When** user updates only the description without changing the title, **Then** the task description is updated while the title remains unchanged.
3. **Given** a task with ID 1 exists, **When** user updates both title and description, **Then** both fields are updated correctly.
4. **Given** the application is running, **When** user attempts to update a task with a non-existent ID (e.g., ID 999), **Then** the system displays an error message "Task not found with ID: 999" and returns to the main menu.
5. **Given** the application is running, **When** user attempts to update a task with an empty new title, **Then** the system displays an error message "Task title cannot be empty" and returns to the main menu without modifying the task.

---

### User Story 4 - Delete Task (Priority: P1)

As a CLI user, I want to delete tasks by their ID so that I can remove completed or unnecessary tasks from my list.

**Why this priority**: Task deletion is necessary to maintain a clean and relevant task list. Without deletion, the list would grow indefinitely with outdated tasks.

**Independent Test**: Can be fully tested by creating multiple tasks, deleting one, and verifying it no longer appears in the task list. Delivers value as a maintainable task manager.

**Acceptance Scenarios**:

1. **Given** three tasks exist with IDs 1, 2, and 3, **When** user deletes task ID 2, **Then** task ID 2 is removed from storage and the task list shows only tasks 1 and 3.
2. **Given** the application is running, **When** user attempts to delete a task with a non-existent ID, **Then** the system displays an error message "Task not found with ID: 999" and returns to the main menu without affecting other tasks.
3. **Given** a single task exists, **When** user deletes that task, **Then** the task is removed and the task list displays "No tasks found. Create your first task to get started!".
4. **Given** a completed task exists, **When** user deletes it, **Then** the task is removed successfully regardless of its completion status.

---

### User Story 5 - Mark Task as Complete (Priority: P1)

As a CLI user, I want to mark tasks as complete so that I can track my progress and differentiate finished work from pending tasks.

**Why this priority**: Task completion tracking is essential for productivity and motivation. Without completion status, users cannot see what they've accomplished.

**Independent Test**: Can be fully tested by creating a task, marking it as complete, and verifying the status indicator changes from ○ to ✓. Delivers immediate value as a progress tracker.

**Acceptance Scenarios**:

1. **Given** a task with status "pending", **When** user marks it as complete, **Then** the task status changes to "completed" and the status indicator changes from ○ to ✓.
2. **Given** a task that is already "completed", **When** user marks it as complete again, **Then** the task remains "completed" and no error is displayed (idempotent operation).
3. **Given** the application is running, **When** user attempts to mark a non-existent task ID as complete, **Then** the system displays an error message "Task not found with ID: 999" and returns to the main menu.
4. **Given** three tasks exist (IDs 1, 2, 3), **When** user marks task ID 2 as complete, **Then** the task list shows task 2 with ✓ indicator while tasks 1 and 3 still show ○ indicators.

---

### User Story 6 - Mark Task as Incomplete (Priority: P2)

As a CLI user, I want to mark completed tasks as incomplete so that I can re-activate tasks that need more work or were marked complete by mistake.

**Why this priority**: Task reactivation prevents accidental completion errors and allows flexibility. Without this feature, once marked complete, a task cannot be worked on again without deletion and re-creation.

**Independent Test**: Can be fully tested by marking a complete task as incomplete and verifying the status indicator changes from ✓ to ○. Delivers value as a flexible task manager with error recovery.

**Acceptance Scenarios**:

1. **Given** a task with status "completed", **When** user marks it as incomplete, **Then** the task status changes to "pending" and the status indicator changes from ✓ to ○.
2. **Given** a task that is already "pending", **When** user marks it as incomplete again, **Then** the task remains "pending" and no error is displayed (idempotent operation).
3. **Given** the application is running, **When** user attempts to mark a non-existent task ID as incomplete, **Then** the system displays an error message "Task not found with ID: 999" and returns to the main menu.

---

### User Story 7 - Help Command (Priority: P2)

As a CLI user, I want to view a help menu showing all available commands so that I can learn how to use the application without guessing.

**Why this priority**: User discoverability and onboarding are critical for usability. Without help documentation, users must experiment to discover functionality.

**Independent Test**: Can be fully tested by running the help command and verifying all commands are listed with descriptions. Delivers value as a self-documenting application.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** user executes the help command, **Then** all available commands are displayed with their names, descriptions, and syntax examples.
2. **Given** the application is running, **When** user executes the help command, **Then** the help text is clearly formatted with commands grouped logically (e.g., Task Management, Status Management, System).
3. **Given** the application is running, **When** user executes the help command, **Then** each command description includes the command number/key needed to execute it.

---

### User Story 8 - Menu Navigation System (Priority: P2)

As a CLI user, I want an interactive menu system so that I can navigate through available actions intuitively without memorizing command syntax.

**Why this priority**: Menu-based navigation improves usability and reduces the learning curve. Without a menu, users must remember specific commands or consult help constantly.

**Independent Test**: Can be fully tested by launching the application and navigating through the menu, verifying each option works correctly. Delivers value as an intuitive CLI application.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** the main menu is displayed, **Then** all available options are numbered (1-9) with clear labels.
2. **Given** the main menu is displayed, **When** user enters "1" (Create Task), **Then** the application prompts for task title and description.
3. **Given** the main menu is displayed, **When** user enters "9" (Exit), **Then** the application displays a goodbye message and terminates.
4. **Given** the main menu is displayed, **When** user enters an invalid option (e.g., "0" or "10"), **Then** the system displays an error message "Invalid option. Please enter a number between 1 and 9." and redisplays the menu.
5. **Given** the main menu is displayed, **When** user completes any action (except Exit), **Then** the application redisplays the main menu to allow further actions.

---

### Edge Cases

- **Empty task list**: What happens when user tries to view, update, or delete tasks when no tasks exist?
  - View: Display "No tasks found. Create your first task to get started!"
  - Update/Delete: Allow operation but return error if specific ID not found
  - Mark Complete/Incomplete: Allow operation but return error if specific ID not found

- **Invalid task ID**: How does system handle non-existent task IDs for update/delete/status operations?
  - Display clear error message: "Task not found with ID: [ID]"
  - Return to main menu without changing application state
  - Do not create new tasks or modify existing ones

- **Special characters in titles/descriptions**: What happens when users include special characters (emojis, Unicode, punctuation)?
  - Accept all valid Unicode characters in titles and descriptions
  - Display characters correctly in task list
  - Preserve exact input without escaping or modification

- **Very long titles/descriptions**: How does system handle titles/descriptions exceeding reasonable lengths?
  - Accept titles up to 500 characters
  - Accept descriptions up to 2000 characters
  - Display long text without breaking formatting (allow line wrapping)
  - Truncate if display width exceeded (with visual indicator like "...")

- **Concurrent operations**: How does system handle rapid consecutive operations (e.g., create task, immediately delete)?
  - Each operation is synchronous and completes before next input is accepted
  - No race conditions due to single-threaded execution
  - In-memory storage ensures immediate consistency

- **Non-numeric menu input**: What happens when user enters letters or symbols in the menu?
  - Display error message: "Invalid input. Please enter a number."
  - Redisplay menu and wait for valid input
  - Do not crash or exit unexpectedly

- **Empty description**: What happens when user creates a task with empty description?
  - Create task successfully with empty description
  - Display empty string or "No description" in task list
  - Allow description to be updated later

- **Whitespace-only inputs**: What happens when user enters only spaces or tabs?
  - Treat as empty input (strip whitespace before validation)
  - For titles: Reject with error "Task title cannot be empty"
  - For descriptions: Accept as empty description

- **Task ID overflow**: What happens when many tasks are created and IDs become large?
  - Auto-generate IDs using incrementing integers (1, 2, 3, ...)
  - No practical limit (Python integers have no maximum)
  - Display full ID regardless of size

- **Keyboard interrupts (Ctrl+C)**: What happens when user interrupts execution?
  - Display graceful exit message: "\nGoodbye!"
  - Cleanly terminate application
  - No corruption or partial writes

## Requirements

### Functional Requirements

- **FR-001**: System MUST provide a command-line interface with interactive menu system
- **FR-002**: System MUST allow users to create tasks with mandatory title and optional description
- **FR-003**: System MUST validate that task title is non-empty (after stripping whitespace)
- **FR-004**: System MUST display all tasks with their IDs, titles, descriptions, status indicators, and creation timestamps
- **FR-005**: System MUST allow users to update task title and/or description by task ID
- **FR-006**: System MUST allow users to delete tasks by task ID
- **FR-007**: System MUST allow users to mark tasks as complete by task ID
- **FR-008**: System MUST allow users to mark tasks as incomplete by task ID
- **FR-009**: System MUST display status indicators: "✓" for completed tasks, "○" for pending tasks
- **FR-010**: System MUST provide a help command listing all available commands with descriptions
- **FR-011**: System MUST auto-generate unique task IDs using incrementing integers starting from 1
- **FR-012**: System MUST store task metadata including: id, title, description, status (pending/completed), created_at (ISO 8601 timestamp)
- **FR-013**: System MUST use in-memory storage (no database or file persistence required)
- **FR-014**: System MUST validate task ID exists before performing update/delete/status operations
- **FR-015**: System MUST handle invalid menu inputs with clear error messages and redisplay menu
- **FR-016**: System MUST accept Unicode characters in task titles and descriptions
- **FR-017**: System MUST enforce maximum length constraints: title (500 chars), description (2000 chars)
- **FR-018**: System MUST display "No tasks found" message when task list is empty
- **FR-019**: System MUST support graceful exit via menu option and keyboard interrupt (Ctrl+C)
- **FR-020**: System MUST display clear error messages for all validation failures

### Key Entities

- **Task**: Represents a todo item with the following attributes:
  - `id` (integer): Unique identifier, auto-generated, immutable
  - `title` (string, max 500 chars): Required task name, non-empty after trimming
  - `description` (string, max 2000 chars): Optional task details, can be empty
  - `status` (enum): Either "pending" or "completed", defaults to "pending"
  - `created_at` (string, ISO 8601): Timestamp of task creation, format: "YYYY-MM-DDTHH:MM:SS.ffffff"
  - Note: Task is an in-memory entity with no persistence in Phase I

- **TaskManager**: Manages the collection of tasks with the following behaviors:
  - Create new tasks with unique IDs
  - Retrieve all tasks
  - Retrieve task by ID
  - Update task title and/or description
  - Delete task by ID
  - Update task status (complete/incomplete)
  - Note: In-memory storage using Python list or dictionary

## Success Criteria

### Measurable Outcomes

- **SC-001**: Users can create a task in under 10 seconds from launching the application
- **SC-002**: Users can view a task list of 50 tasks in under 2 seconds
- **SC-003**: 100% of users can successfully complete primary task management actions (create, view, update, delete, mark complete) on first attempt without consulting help
- **SC-004**: All validation errors provide clear, actionable messages that guide users to correct input
- **SC-005**: Application handles empty task list gracefully without crashing or displaying unhelpful messages
- **SC-006**: Application starts in under 1 second on Python 3.13+
- **SC-007**: All menu options execute in under 100ms (excluding user input time)
- **SC-008**: Application displays all tasks correctly regardless of Unicode content (emojis, accented characters, non-Latin scripts)
- **SC-009**: Application terminates cleanly (exit code 0) after normal exit or keyboard interrupt
- **SC-010**: Code follows Python PEP 8 style guide and maintains 80%+ code coverage if tests are added

## Non-Functional Requirements

### Performance

- **NFR-001**: Application startup time: < 1 second
- **NFR-002**: Menu response time: < 100ms (excluding user input)
- **NFR-003**: Task list display time: < 2 seconds for up to 100 tasks
- **NFR-004**: No perceptible delay for task creation, update, delete operations

### Usability

- **NFR-001**: Menu options numbered 1-9 for easy keyboard navigation
- **NFR-002**: Clear, descriptive labels for all menu options
- **NFR-003**: Consistent error message format: "[Operation] failed: [reason]"
- **NFR-004**: User-friendly prompts with clear instructions (e.g., "Enter task title:")
- **NFR-005**: Help command available from main menu
- **NFR-006**: Status indicators use universally recognized symbols (✓ for complete, ○ for pending)

### Maintainability

- **NFR-001**: Code organized into logical functions with single responsibilities
- **NFR-002**: Clear function and variable names following Python naming conventions
- **NFR-003**: Docstrings for all public functions explaining purpose, parameters, and return values
- **NFR-004**: No code duplication (DRY principle)
- **NFR-005**: Entry point at `/src/main.py` as specified

### Compatibility

- **NFR-001**: Python 3.13+ compatibility
- **NFR-002**: WSL 2 support for Windows users documented in setup instructions
- **NFR-003**: Cross-platform compatibility (Windows, macOS, Linux) with consistent behavior
- **NFR-004**: Terminal-independent (works in cmd, PowerShell, Bash, zsh, fish)

### Error Handling

- **NFR-001**: All user input validated before processing
- **NFR-002**: No unhandled exceptions (try-catch blocks around all user-facing operations)
- **NFR-003**: Graceful degradation for unexpected errors (display error and return to menu)
- **NFR-004**: Application never crashes due to invalid user input

## Setup and Installation Requirements

### Prerequisites

- Python 3.13 or higher installed
- Command-line terminal (cmd, PowerShell, Bash, etc.)
- For Windows users: WSL 2 recommended for better compatibility

### Installation Steps

1. Clone or download the project repository
2. Navigate to the project root directory
3. Verify Python version: `python --version` (should show 3.13+)
4. No additional dependencies or packages required (pure Python)

### Running the Application

1. Open terminal/command prompt
2. Navigate to project directory: `cd /path/to/Todo-App`
3. Run the application: `python src/main.py`
4. Follow the on-screen menu prompts

### WSL 2 Setup for Windows Users

1. Install WSL 2:
   - Open PowerShell as Administrator
   - Run: `wsl --install`
   - Restart computer if prompted
2. Open Ubuntu terminal (or preferred Linux distribution)
3. Install Python 3.13+:
   - Update packages: `sudo apt update`
   - Install Python: `sudo apt install python3.13 python3-pip`
4. Navigate to project directory (access Windows files via `/mnt/c/Users/...`)
5. Run: `python3 src/main.py`

## Command Reference

### Menu Options

| Option | Command | Description | Example Usage |
|--------|---------|-------------|---------------|
| 1 | Create Task | Create a new task with title and optional description | Menu > 1 > Enter title > Enter description (optional) |
| 2 | View All Tasks | Display all tasks with status indicators | Menu > 2 |
| 3 | Update Task | Update title and/or description of an existing task | Menu > 3 > Enter task ID > Enter new title > Enter new description (optional) |
| 4 | Delete Task | Delete a task by its ID | Menu > 4 > Enter task ID |
| 5 | Mark Complete | Mark a task as completed | Menu > 5 > Enter task ID |
| 6 | Mark Incomplete | Mark a task as incomplete | Menu > 6 > Enter task ID |
| 7 | Help | Display help menu with all commands | Menu > 7 |
| 8 | Clear Tasks | Clear all tasks (resets application state) | Menu > 8 > Confirm (y/n) |
| 9 | Exit | Exit the application | Menu > 9 |

### Input Syntax

- **Menu Selection**: Enter a number (1-9) to select an option
- **Task Title**: Required, non-empty string up to 500 characters
- **Task Description**: Optional, can be empty, up to 2000 characters
- **Task ID**: Integer, must correspond to existing task
- **Confirmation**: Enter "y" or "n" for yes/no prompts

### Error Messages

- "Invalid option. Please enter a number between 1 and 9." - Invalid menu selection
- "Task title cannot be empty." - Empty or whitespace-only task title
- "Task not found with ID: [ID]" - Non-existent task ID
- "Title too long. Maximum 500 characters allowed." - Title exceeds length limit
- "Description too long. Maximum 2000 characters allowed." - Description exceeds length limit
- "Invalid input. Please enter a number." - Non-numeric input where number expected

## Data Model

### Task Entity Schema

```yaml
Task:
  id:
    type: integer
    constraints: unique, auto-incrementing, immutable
    example: 1
  title:
    type: string
    constraints: required, max-length 500, non-empty after trimming
    example: "Buy groceries"
  description:
    type: string
    constraints: optional, max-length 2000, can be empty
    example: "Milk, bread, eggs, and vegetables"
  status:
    type: enum
    values: ["pending", "completed"]
    default: "pending"
    example: "pending"
  created_at:
    type: string
    format: ISO 8601 timestamp
    example: "2026-01-05T14:30:45.123456"
```

### Task List Structure

The application maintains an in-memory list of tasks:

```python
tasks = [
    Task(id=1, title="Buy groceries", description="Milk, bread, eggs", status="pending", created_at="2026-01-05T14:30:45.123456"),
    Task(id=2, title="Complete project", description="Submit final report", status="completed", created_at="2026-01-05T15:45:30.654321"),
    # ... more tasks
]
```

### Storage Implementation

- **Phase I**: In-memory storage using Python list
- **Persistence**: None (data lost on application exit)
- **Data Access**: Direct list/dictionary operations
- **Thread Safety**: Not applicable (single-threaded CLI application)

## Testing Requirements

### Unit Test Scenarios

- Test task creation with valid title and description
- Test task creation with valid title and empty description
- Test task creation with empty title (should fail)
- Test task creation with whitespace-only title (should fail)
- Test task creation with maximum length title (500 chars)
- Test task creation with title exceeding maximum length (should fail)
- Test task ID auto-generation (incrementing from 1)
- Test task status update from pending to completed
- Test task status update from completed to incomplete
- Test task status update when already completed (idempotent)
- Test task status update when already pending (idempotent)
- Test task update of title only
- Test task update of description only
- Test task update of both title and description
- Test task update with empty title (should fail)
- Test task deletion of valid task
- Test task deletion of non-existent task (should fail)
- Test task list display with multiple tasks
- Test task list display with empty list
- Test task list display with long titles
- Test menu navigation with valid options
- Test menu navigation with invalid options
- Test menu navigation with non-numeric input

### Integration Test Scenarios

- Create task -> Verify it appears in task list
- Create task -> Mark as complete -> Verify status changed
- Create task -> Update title -> Verify update persists
- Create task -> Delete -> Verify it's removed from list
- Create multiple tasks -> Mark some complete -> View all -> Verify correct status indicators
- Create task -> View help -> Verify all commands listed
- Create task -> Exit -> Restart -> Verify data not persisted (expected behavior)

### Edge Case Test Scenarios

- Task title with emojis: "🎉 Complete project ✨"
- Task title with Unicode characters: "完成项目" (Chinese), "Compléter le projet" (French)
- Task description with special characters: "Meeting @ 3pm with John & Jane (Room 101)"
- Very long title (500 characters) - verify display
- Very long description (2000 characters) - verify display
- Create 100 tasks - verify performance and display
- Rapid consecutive operations (create, update, delete, mark)
- Keyboard interrupt during various operations

## Project Structure

```
Todo-App/
├── src/
│   └── main.py              # Entry point, CLI application
├── specs/
│   └── console-app/
│       └── spec.md          # This specification file
├── .specify/
│   ├── memory/
│   │   └── constitution.md  # Project constitution
│   └── templates/
│       └── [templates]      # SDD templates
├── .claude/
│   └── [agent configs]      # Agent configurations
├── CLAUDE.md                # Project instructions
└── README.md                # Project documentation (to be created)
```

## Known Limitations (Phase I)

- No data persistence: Tasks are lost when application exits
- No user authentication: Single-user, no login required
- No task filtering or sorting: All tasks displayed in creation order
- No task search functionality: Must view all tasks to find specific ones
- No task priority levels or due dates
- No task categories or tags
- No export/import functionality
- No undo/redo functionality
- No concurrent access support
- No remote/cloud synchronization

## Future Phases (Out of Scope for Phase I)

- Phase II: Web application with React frontend and FastAPI backend
- Phase III: Database integration (PostgreSQL)
- Phase IV: AI chatbot integration for task management
- Phase V: Cloud deployment (Vercel/AWS)
- Advanced features: Task filtering, sorting, search, categories, due dates, reminders, collaboration

---

**Version**: 1.0.0
**Status**: Draft
**Next Review**: After implementation plan generation
