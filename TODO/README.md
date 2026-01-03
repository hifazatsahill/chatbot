# Phase 0 Console Todo App

**Status**: ✅ PRODUCTION READY

A simple, in-memory command-line todo application built with Python 3.11+. This is Phase 0 of the Evolution of Todo project - a minimal viable product (MVP) that demonstrates core task management functionality.

## Features

- ✅ Create tasks with descriptions
- ✅ List all tasks with completion status
- ✅ Mark tasks as complete
- ✅ Delete tasks
- ✅ Built-in help system
- ✅ Graceful exit handling

## Requirements

- Python 3.11 or higher
- No external dependencies (stdlib only)

## Quick Start

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd <repository-name>

# Run the application (no installation needed!)
python src/todo.py
```

### Usage

```
Welcome to Todo Console App (Phase 0)
Type 'help' for available commands.
> add Buy groceries
Task added: Buy groceries
> add Complete project report
Task added: Complete project report
> list
Your tasks:
1. [ ] Buy groceries
2. [ ] Complete project report
> complete 1
Task completed: Buy groceries
> list
Your tasks:
1. [✓] Buy groceries
2. [ ] Complete project report
> exit
Goodbye!
```

## Available Commands

| Command | Syntax | Description |
|---------|--------|-------------|
| `add` | `add <description>` | Create a new task |
| `list` | `list` | Display all tasks |
| `complete` | `complete <id>` | Mark a task as done |
| `delete` | `delete <id>` | Remove a task |
| `help` | `help` | Show available commands |
| `exit` | `exit` or `quit` | Exit the application |

## Development

### Install Development Dependencies

```bash
pip install -r requirements-dev.txt
```

### Run Tests

```bash
# Run validation tests
python test_manual.py

# Or run pytest (when test suite is available)
pytest
```

### Code Quality

```bash
# Linting (✓ passing)
python -m ruff check src/

# Type checking (✓ passing)
python -m mypy src/

# Format code
python -m ruff format src/
```

## Project Structure

```
.
├── src/
│   └── todo.py              # Main application
├── tests/
│   ├── test_task.py         # Task class tests
│   ├── test_commands.py     # Command handler tests
│   └── test_integration.py  # Full workflow tests
├── specs/
│   └── 001-console-app/     # Feature specifications
├── README.md                # This file
├── requirements-dev.txt     # Development dependencies
└── .gitignore              # Git ignore patterns
```

## Limitations (Phase 0)

This Phase 0 MVP intentionally excludes features planned for future phases:

- ❌ No persistence (tasks lost on exit)
- ❌ No task editing (delete and re-add instead)
- ❌ No priorities or due dates
- ❌ No categories or tags
- ❌ No search or filtering

## Future Phases

- **Phase I**: Persistence layer (save/load between sessions)
- **Phase II**: Web interface and REST API
- **Phase III**: AI-powered natural language commands
- **Phase IV**: Advanced features (priorities, due dates, reminders)
- **Phase V**: Cloud-native deployment with full observability

## Contributing

See the `specs/001-console-app/` directory for complete feature specifications, implementation plans, and task breakdown.

## License

[Add your license here]

## Questions?

See `specs/001-console-app/quickstart.md` for detailed usage guide and troubleshooting.
