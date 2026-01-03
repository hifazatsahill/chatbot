# CLI Interface Contract: Phase 0 Console Todo App

**Date**: 2026-01-03
**Feature**: Phase 0 Console Todo App
**Branch**: 001-console-app
**Version**: 1.0.0

## Overview

This document defines the command-line interface contract for the Phase 0 console todo application. It specifies exact command syntax, input formats, output formats, and error messages.

## Application Lifecycle

### Startup

**Execution**:
```bash
python src/todo.py
```

**Expected Output**:
```
Welcome to Todo Console App (Phase 0)
Type 'help' for available commands.
>
```

**Behavior**:
1. Display welcome message
2. Display help prompt
3. Show command prompt (`>`)
4. Wait for user input

**Exit Codes**:
- `0`: Normal exit via 'exit' or 'quit' command
- `0`: Normal exit via Ctrl+C (graceful)
- `1`: Abnormal exit (unhandled exception - should not occur)

### Shutdown

**User-Initiated**:
```
> exit
Goodbye!
```
or
```
> quit
Goodbye!
```

**Ctrl+C**:
```
> ^C
Goodbye!
```

**Behavior**:
1. Display "Goodbye!" message
2. Exit with code 0
3. No cleanup needed (in-memory data discarded)

## Command Interface

### Command Syntax

**General Format**:
```
<command> [arguments]
```

**Rules**:
- Commands are case-insensitive ('ADD', 'add', 'Add' all accepted)
- Arguments separated by spaces
- Leading/trailing whitespace ignored
- Empty lines ignored (redisplay prompt)

### Command: `add`

**Purpose**: Create a new task

**Syntax**:
```
add <description>
```

**Parameters**:
- `description`: Task description text (1-500 characters after trimming)

**Examples**:
```
> add Buy groceries
Task added: Buy groceries

> add Complete project report for team meeting
Task added: Complete project report for team meeting

> add    Task with extra spaces
Task added: Task with extra spaces
```

**Success Output**:
```
Task added: <description>
>
```

**Error Cases**:

| Input | Error Message |
|-------|---------------|
| `add` | `Error: Task description cannot be empty` |
| `add    ` (whitespace only) | `Error: Task description cannot be empty` |
| `add <501+ chars>` | `Error: Task description cannot exceed 500 characters` |

**Validation**:
1. Trim leading/trailing whitespace from description
2. Reject if empty after trimming
3. Reject if >500 characters after trimming
4. Accept all printable characters

**State Changes**:
- New Task created with auto-assigned ID
- Task added to in-memory list
- ID counter incremented

---

### Command: `list`

**Purpose**: Display all tasks

**Syntax**:
```
list
```

**Parameters**: None

**Examples** (with tasks):
```
> list
Your tasks:
1. [ ] Buy groceries
2. [✓] Complete project report
3. [ ] Call dentist
>
```

**Examples** (no tasks):
```
> list
No tasks yet. Use 'add <description>' to create your first task.
>
```

**Output Format**:

**Header** (when tasks exist):
```
Your tasks:
```

**Task Line Format**:
```
<id>. <status> <description>
```

Where:
- `<id>`: Task ID (integer)
- `<status>`: `[ ]` for pending, `[✓]` for completed
- `<description>`: Full description (truncated to 100 chars + "..." if longer)

**Empty List Message**:
```
No tasks yet. Use 'add <description>' to create your first task.
```

**Sorting**: Tasks displayed in creation order (ID ascending)

**Error Cases**: None (command always succeeds)

---

### Command: `complete`

**Purpose**: Mark a task as completed

**Syntax**:
```
complete <id>
```

**Parameters**:
- `id`: Task ID (positive integer)

**Examples**:
```
> complete 2
Task completed: Complete project report
>
```

**Success Output**:
```
Task completed: <description>
>
```

**Error Cases**:

| Input | Error Message |
|-------|---------------|
| `complete` | `Error: Task ID required. Usage: complete <id>` |
| `complete abc` | `Error: Invalid task ID 'abc'. Must be a number.` |
| `complete -5` | `Error: Invalid task ID -5. Must be positive.` |
| `complete 99` (not found) | `Error: Task 99 not found` |

**Validation**:
1. Require ID argument
2. Parse ID as integer
3. Verify ID is positive
4. Verify task exists

**State Changes**:
- Task `completed` flag set to `True`
- Task remains in list (not removed)

**Idempotency**: Completing an already-completed task succeeds (no error, displays confirmation)

---

### Command: `delete`

**Purpose**: Remove a task from the list

**Syntax**:
```
delete <id>
```

**Parameters**:
- `id`: Task ID (positive integer)

**Examples**:
```
> delete 2
Task deleted: Complete project report
>
```

**Success Output**:
```
Task deleted: <description>
>
```

**Error Cases**:

| Input | Error Message |
|-------|---------------|
| `delete` | `Error: Task ID required. Usage: delete <id>` |
| `delete xyz` | `Error: Invalid task ID 'xyz'. Must be a number.` |
| `delete 0` | `Error: Invalid task ID 0. Must be positive.` |
| `delete 99` (not found) | `Error: Task 99 not found` |

**Validation**:
1. Require ID argument
2. Parse ID as integer
3. Verify ID is positive
4. Verify task exists

**State Changes**:
- Task removed from in-memory list
- ID NOT reused (counter continues)
- Remaining tasks keep their original IDs (no renumbering)

---

### Command: `help`

**Purpose**: Display available commands

**Syntax**:
```
help
```

**Parameters**: None

**Examples**:
```
> help
Available commands:
  add <description>  - Create a new task
  list               - Display all tasks
  complete <id>      - Mark a task as complete
  delete <id>        - Remove a task
  help               - Show this help message
  exit, quit         - Exit the application
>
```

**Output Format**:
```
Available commands:
  <command> <args>  - <description>
  ...
```

**Error Cases**: None (command always succeeds)

---

### Command: `exit` / `quit`

**Purpose**: Exit the application

**Syntax**:
```
exit
```
or
```
quit
```

**Parameters**: None

**Examples**:
```
> exit
Goodbye!
```

**Output**:
```
Goodbye!
```

**Behavior**:
- Display farewell message
- Exit process with code 0
- Discard all in-memory data

**Error Cases**: None (command always succeeds)

---

### Unknown Commands

**Examples**:
```
> foo
Error: Unknown command 'foo'. Type 'help' for available commands.
>

> save
Error: Unknown command 'save'. Type 'help' for available commands.
>
```

**Error Message Format**:
```
Error: Unknown command '<command>'. Type 'help' for available commands.
```

**Behavior**:
- Display error with the invalid command name
- Suggest using 'help' command
- Remain in command loop (don't exit)

## Input/Output Specifications

### Standard Input (stdin)

**Source**: User keyboard input via terminal

**Encoding**: UTF-8

**Line Termination**: Platform-specific (handled by Python `input()`)

**Special Keys**:
- `Enter`: Submit command
- `Ctrl+C`: Trigger signal handler (graceful exit)
- `Ctrl+D` / `Ctrl+Z`: End of input (not handled - app exits)

### Standard Output (stdout)

**Destination**: Terminal display

**Encoding**: UTF-8

**Line Termination**: `\n` (LF on all platforms)

**Formatting**:
- No ANSI color codes (plain text only)
- No cursor manipulation
- No terminal clearing
- Maximum line width: 80 characters (descriptions truncated if longer)

### Standard Error (stderr)

**Not Used**: All output (including errors) goes to stdout for simplicity

**Rationale**: Console app for interactive use; no need to separate error stream

## Prompt Symbol

**Format**: `> ` (greater-than sign followed by space)

**Behavior**:
- Displayed after every command completion
- Displayed on new line after output
- Signals readiness for next command

## Error Message Format

**General Pattern**:
```
Error: <specific error description>
```

**Rules**:
- All errors prefixed with "Error: "
- Error messages are complete sentences (no periods)
- Provide actionable guidance where possible
- Suggest 'help' command for unknown commands
- Suggest 'list' command when task IDs not found

**No Stack Traces**: User never sees Python tracebacks (all exceptions caught and converted to friendly messages)

## Session Behavior

### State Persistence

**Within Session**:
- All tasks stored in memory
- Task IDs preserved throughout session
- Deleted task IDs NOT reused

**Between Sessions**:
- No data persistence (spec A-004)
- Each app launch starts fresh (empty task list, ID counter at 1)
- No state files, databases, or configuration

### Resource Limits

**Practical Limits** (not enforced):
- Maximum 1000 tasks (spec A-007) - no hard limit in code
- Maximum 500 characters per description - enforced
- Maximum memory: ~100KB for 1000 tasks - negligible

**No Warnings**: App doesn't warn about approaching limits (unnecessary for Phase 0)

## Example Session

**Complete Workflow**:
```
$ python src/todo.py
Welcome to Todo Console App (Phase 0)
Type 'help' for available commands.
> add Buy groceries
Task added: Buy groceries
> add Complete project report
Task added: Complete project report
> add Call dentist
Task added: Call dentist
> list
Your tasks:
1. [ ] Buy groceries
2. [ ] Complete project report
3. [ ] Call dentist
> complete 2
Task completed: Complete project report
> list
Your tasks:
1. [ ] Buy groceries
2. [✓] Complete project report
3. [ ] Call dentist
> delete 1
Task deleted: Buy groceries
> list
Your tasks:
2. [✓] Complete project report
3. [ ] Call dentist
> help
Available commands:
  add <description>  - Create a new task
  list               - Display all tasks
  complete <id>      - Mark a task as complete
  delete <id>        - Remove a task
  help               - Show this help message
  exit, quit         - Exit the application
> exit
Goodbye!
$
```

## Contract Validation

**Acceptance Criteria**:
- ✅ All commands match specified syntax
- ✅ All output formats match specifications
- ✅ All error messages match specifications
- ✅ Graceful handling of Ctrl+C
- ✅ Consistent prompt display
- ✅ Session behavior matches spec

**Testing Strategy**:
- Integration tests simulate user input and verify output
- Use `io.StringIO` to capture stdout
- Validate exact string matches for messages
- Test all error cases and edge conditions

## Version History

**Version 1.0.0** (2026-01-03):
- Initial CLI contract for Phase 0
- 6 commands: add, list, complete, delete, help, exit/quit
- In-memory storage, no persistence

**Future Versions**:
- Version 1.1.0 (Phase I): Add persistence-related commands (save, load)
- Version 2.0.0 (Phase II): Deprecate CLI, move to API
- Version 3.0.0 (Phase III): Add natural language interface
