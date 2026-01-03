# Research: Phase 0 Console Todo App

**Date**: 2026-01-03
**Feature**: Phase 0 Console Todo App
**Branch**: 001-console-app

## Overview

This document captures research findings and technical decisions for implementing the Phase 0 console todo application. All decisions prioritize simplicity, maintainability, and alignment with constitution principles.

## Technology Selection

### Decision: Python 3.11+ (Standard Library Only)

**Rationale**:
- **Simplicity**: Standard library provides all needed functionality (no external dependencies)
- **Cross-platform**: Works on Windows, macOS, Linux without modification
- **Performance**: More than sufficient for 100-1000 task in-memory operations (<2ms per operation)
- **Type Safety**: Python 3.11+ offers improved type hints for better code quality
- **Constitution Alignment**: Simple technology choice supports iterative progression (easy to extend in future phases)

**Alternatives Considered**:
- **Node.js/JavaScript**: Rejected - unnecessary async complexity for simple console app
- **Go**: Rejected - overkill for Phase 0, adds compilation step
- **Rust**: Rejected - steep learning curve, unnecessary performance optimization for MVP
- **Bash/Shell**: Rejected - poor data structure support, limited error handling

**Standard Library Modules Used**:
- `sys`: Command-line arguments, stdin/stdout, exit handling
- `signal`: Graceful Ctrl+C handling
- `dataclasses` or `typing.NamedTuple`: Task entity definition
- `enum`: Command types (for extensibility)
- `re`: Input parsing and validation

### Decision: No External Dependencies

**Rationale**:
- **Simplicity**: Eliminates dependency management, version conflicts, security vulnerabilities
- **Fast Startup**: No virtual environment or package installation needed
- **Portability**: Single file can be copied and run anywhere with Python 3.11+
- **Constitution Alignment**: Aligns with "simplicity first" and iterative progression

**Future Consideration**: Phase I will introduce `sqlite3` (stdlib) for persistence, still maintaining zero external dependencies.

## Architecture Pattern

### Decision: REPL (Read-Eval-Print Loop) with Command Handler Pattern

**Rationale**:
- **User Experience**: Interactive loop matches console application expectations (similar to shells, database CLIs)
- **Extensibility**: Command handler pattern allows easy addition of new commands in future phases
- **Testability**: Commands can be unit tested independently
- **Separation of Concerns**: Clear separation between parsing, validation, execution, output

**Pattern Structure**:
```
┌─────────────────────────────────────┐
│         Main Loop (REPL)            │
│  1. Display prompt                  │
│  2. Read user input                 │
│  3. Parse command + args            │
│  4. Dispatch to handler             │
│  5. Display result                  │
└─────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      Command Dispatcher             │
│  Maps command strings to handlers   │
└─────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      Command Handlers               │
│  - add_task()                       │
│  - list_tasks()                     │
│  - complete_task()                  │
│  - delete_task()                    │
│  - show_help()                      │
│  - exit_app()                       │
└─────────────────────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│      Task Manager                   │
│  In-memory storage (list)           │
│  CRUD operations                    │
│  ID generation                      │
└─────────────────────────────────────┘
```

**Alternatives Considered**:
- **Argument-based CLI** (like `git add`): Rejected - less interactive, doesn't match "console app" requirement from spec
- **Menu-driven interface** (numbered options): Rejected - more verbose, less efficient for power users
- **Curses/TUI framework**: Rejected - overkill for Phase 0, adds complexity

## Data Storage Strategy

### Decision: In-Memory List with Linear Search

**Rationale**:
- **Simplicity**: Python list is straightforward, well-understood, requires no imports
- **Performance**: Linear search O(n) is acceptable for <1000 tasks (worst case <1ms on modern hardware)
- **Spec Compliance**: Spec explicitly requires no persistence - in-memory storage only
- **Future Migration**: Easy to swap with SQLite in Phase I (same CRUD interface)

**Task ID Strategy**:
- Sequential integer IDs starting from 1
- IDs assigned on creation (counter-based)
- IDs NOT reused after deletion (maintains reference stability during session)
- ID counter continues incrementing even after deletions

**Alternatives Considered**:
- **Dictionary (hash map)**: Rejected - offers no benefit over list for small datasets; list preserves insertion order naturally
- **Deque**: Rejected - no performance benefit for our use case (random access needed for ID lookup)
- **SQLite in-memory**: Rejected - adds unnecessary complexity for Phase 0

## Input Handling & Validation

### Decision: Simple String Parsing with Explicit Error Messages

**Approach**:
1. Read full line of input
2. Split on first space to get command + arguments
3. Validate command exists (show error + help suggestion if not)
4. Validate arguments (e.g., numeric ID, non-empty description)
5. Execute command or return specific error

**Validation Rules** (from spec):
- Task descriptions: 1-500 characters after trimming whitespace
- Task IDs: Must be positive integers matching existing task
- Commands: Must match known command list (add, list, complete, delete, help, exit/quit)

**Error Message Strategy**:
- Prefix all errors with "Error: " for consistency
- Provide actionable guidance (e.g., "Error: Task 99 not found. Use 'list' to see available tasks.")
- Suggest 'help' command for unknown commands

**Alternatives Considered**:
- **argparse module**: Rejected - designed for CLI arguments, not interactive shell
- **cmd module**: Rejected - adds unnecessary framework overhead
- **Regular expressions for all parsing**: Rejected - overkill for simple space-delimited commands

## Signal Handling

### Decision: Graceful Ctrl+C Handling with signal.signal

**Rationale**:
- **User Experience**: Spec requires graceful exit on Ctrl+C (FR-010)
- **No Error Messages**: signal handler displays "Goodbye!" instead of stack trace
- **Cleanup**: Ensures proper exit (though no cleanup needed for Phase 0)

**Implementation**:
```python
import signal
def signal_handler(sig, frame):
    print("\nGoodbye!")
    sys.exit(0)
signal.signal(signal.SIGINT, signal_handler)
```

**Alternatives Considered**:
- **Try-catch KeyboardInterrupt**: Possible but less clean; signal handler is idiomatic
- **Ignore signal**: Rejected - poor UX, violates spec

## Testing Strategy

### Decision: pytest with Unit + Integration Tests

**Rationale**:
- **Constitution Alignment**: Quality standards require testing
- **pytest Benefits**: Simple syntax, rich assertions, fixture support, widely adopted
- **Separation**: Unit tests for individual functions, integration tests for full workflows
- **Coverage Target**: 80%+ per constitution (business logic only)

**Test Categories**:

1. **Unit Tests** (`test_task.py`):
   - Task creation, validation
   - ID generation
   - Task completion toggle
   - Task comparison/equality

2. **Unit Tests** (`test_commands.py`):
   - Command parsing
   - Individual command handler logic
   - Error message generation
   - Input validation

3. **Integration Tests** (`test_integration.py`):
   - Full user workflows from spec acceptance scenarios
   - US1: Add + List workflow
   - US2: Add + Complete + List workflow
   - US3: Add + Delete + List workflow
   - Error scenarios (invalid IDs, empty input, unknown commands)

**Testing Tools**:
- `pytest`: Test runner
- `pytest-cov`: Coverage reporting
- `io.StringIO`: Capture stdout for output testing

**Alternatives Considered**:
- **unittest**: Rejected - more verbose, less Pythonic
- **doctest**: Rejected - insufficient for comprehensive testing
- **No tests**: Rejected - violates constitution quality standards

## Code Quality Tools

### Decision: Ruff (linting) + mypy (type checking)

**Rationale**:
- **Constitution Requirement**: Code quality section mandates Ruff and mypy
- **Ruff**: Fast, all-in-one linter/formatter (replaces Black, isort, flake8)
- **mypy**: Static type checking catches errors before runtime
- **Enforcement**: Run in CI/CD before merge

**Configuration**:
- Ruff: Default rules + strict mode
- mypy: `--strict` flag for maximum type safety

**Alternatives Considered**:
- **Black + flake8 + isort**: Rejected - Ruff consolidates all three with better performance
- **pylint**: Rejected - slower, more opinionated than needed
- **No linting**: Rejected - violates constitution

## Performance Considerations

### Decision: No Optimization Needed for Phase 0

**Rationale**:
- **Spec Requirements**: All performance targets easily met with naive implementation
  - Startup < 1s: Python interpreter starts in ~100ms
  - Command response < 100ms: Linear search on 100 tasks = <1ms
  - List 100 tasks: String concatenation + print = <10ms
- **Premature Optimization**: Violates "simplicity first" principle
- **Future Phases**: Can optimize when adding persistence (Phase I) or scaling (Phase II-V)

**Performance Notes**:
- List operations (append, remove by index) are O(1) amortized
- Linear search for task by ID is O(n) but acceptable for n<1000
- No need for indexing, caching, or data structure optimization

## File Organization

### Decision: Single Module (`src/todo.py`) for Phase 0

**Rationale**:
- **Simplicity**: 300-500 lines fits comfortably in single file
- **No Premature Abstraction**: Avoid creating separate modules until complexity demands it
- **Easy Navigation**: Single file is easier to understand for new contributors
- **Future Split**: Can easily extract Task, CommandParser, TaskManager to separate modules in Phase I

**Module Structure** (within single file):
```python
# 1. Imports
# 2. Task class definition
# 3. TaskManager class (in-memory storage)
# 4. Command handler functions
# 5. Main REPL loop
# 6. Entry point (if __name__ == "__main__")
```

**Alternatives Considered**:
- **Separate modules**: Rejected - overkill for Phase 0 size
- **Class-based commands**: Rejected - functional approach simpler for small command set

## Cross-Platform Compatibility

### Decision: Python stdlib abstractions ensure portability

**Considerations**:
- **Line Endings**: Python's `input()` handles Windows (CRLF) and Unix (LF) automatically
- **File Paths**: Not applicable (no file I/O in Phase 0)
- **Signal Handling**: `signal.SIGINT` works on all platforms for Ctrl+C
- **Console Encoding**: Python 3.11+ handles UTF-8 by default on all platforms

**Testing Matrix**:
- Primary development: Windows
- CI testing: Linux (GitHub Actions)
- Manual testing: macOS (if available)

## Edge Cases & Error Handling

### Research Findings: Comprehensive Error Coverage Required

**Identified Edge Cases** (from spec):
1. **Unknown commands**: Show error + suggest 'help'
2. **Empty task descriptions**: Reject with clear error
3. **Invalid task IDs**: Non-numeric or non-existent
4. **Long descriptions**: Accept up to 500 chars, truncate display to 100 chars + "..."
5. **Duplicate descriptions**: Allow (tasks distinguished by ID)
6. **Empty task list operations**: Show friendly "No tasks" message
7. **Whitespace-only input**: Trim and validate
8. **Special characters**: Allow all printable characters

**Error Handling Strategy**:
- Never show stack traces to users
- Prefix all errors with "Error: "
- Provide actionable guidance in error messages
- Use try-except sparingly (validate proactively instead of catching exceptions)

## Extensibility for Future Phases

### Design Decisions Supporting Future Evolution

**Phase I (Persistence)**:
- `TaskManager` class abstracts storage - can swap in-memory list for SQLite
- Task class designed to map to database schema
- Command handlers don't depend on storage implementation

**Phase II (API)**:
- Command handlers can become API endpoint handlers with minimal changes
- Task class can serialize to JSON (dataclass with asdict() support)
- Validation logic can be reused for API input validation

**Phase III (AI Integration)**:
- Command parser designed to accept natural language input
- Command names can become intent categories
- Handler functions remain unchanged (AI maps language to structured commands)

**Phase V (Cloud-Native)**:
- Single process design allows containerization
- No shared state (stateless by design in Phase 0)
- Logging strategy (print statements) can be swapped for structured logging

## Development Workflow

### Implementation Order

1. **Setup** (Phase 1 of tasks):
   - Create project structure
   - Initialize git, README, requirements-dev.txt
   - Configure ruff, mypy

2. **Core Models** (Phase 2 of tasks):
   - Implement Task class with validation
   - Implement TaskManager with CRUD operations
   - Unit tests for Task and TaskManager

3. **Command Handlers** (Phase 3 of tasks):
   - Implement each command handler (add, list, complete, delete, help, exit)
   - Unit tests for each handler

4. **REPL Integration** (Phase 4 of tasks):
   - Implement main loop with command parsing
   - Signal handling for Ctrl+C
   - Welcome message and prompt display
   - Integration tests for full workflows

5. **Polish** (Phase 5 of tasks):
   - Error message refinement
   - Help text formatting
   - Output formatting (alignment, visual indicators)
   - Final testing and validation

## Assumptions Validated

All assumptions from spec (A-001 through A-008) are validated and supported by technical decisions:

- ✅ **A-001**: Console/terminal environment - Python stdlib handles this
- ✅ **A-002**: Single user session - in-memory storage supports this
- ✅ **A-003**: English only - hardcoded strings in English
- ✅ **A-004**: No persistence - in-memory list only
- ✅ **A-005**: No editing - only add/delete commands
- ✅ **A-006**: Stable IDs - counter-based, no reuse
- ✅ **A-007**: Max 1000 tasks - no enforcement needed (performance acceptable)
- ✅ **A-008**: Basic text display - no colors/formatting dependencies

## Summary

All technical unknowns resolved. Python 3.11+ with stdlib-only approach provides:
- ✅ Simplicity (single file, no dependencies)
- ✅ Performance (exceeds all spec requirements)
- ✅ Maintainability (clear structure, comprehensive tests)
- ✅ Extensibility (designed for future phases)
- ✅ Constitution compliance (all principles satisfied)

**Status**: Ready for Phase 1 (Design & Contracts)
