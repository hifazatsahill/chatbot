# Quickstart Guide: Phase 0 Console Todo App

**Date**: 2026-01-03
**Feature**: Phase 0 Console Todo App
**Branch**: 001-console-app

## Prerequisites

**Required**:
- Python 3.11 or higher
- Terminal/command prompt access

**Optional** (for development):
- Git (for version control)
- pytest (for running tests)
- ruff (for linting)
- mypy (for type checking)

**Check Python Version**:
```bash
python --version
# Should display: Python 3.11.x or higher
```

If Python 3.11+ is not installed:
- **Windows**: Download from [python.org](https://www.python.org/downloads/)
- **macOS**: `brew install python@3.11`
- **Linux**: `sudo apt install python3.11` (or equivalent for your distro)

## Installation

### Option 1: End User (Run Only)

**Step 1**: Clone or download the repository
```bash
git clone <repository-url>
cd <repository-name>
```

**Step 2**: Run the application
```bash
python src/todo.py
```

That's it! No dependencies to install, no virtual environment needed.

### Option 2: Developer (Run + Test + Contribute)

**Step 1**: Clone the repository
```bash
git clone <repository-url>
cd <repository-name>
```

**Step 2**: Create virtual environment (recommended)
```bash
python -m venv venv

# Activate virtual environment:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

**Step 3**: Install development dependencies
```bash
pip install -r requirements-dev.txt
```

**Step 4**: Run tests to verify installation
```bash
pytest
```

Expected output:
```
======================== test session starts ========================
collected X items

tests/test_task.py ............                               [ 40%]
tests/test_commands.py ............                           [ 80%]
tests/test_integration.py ......                              [100%]

======================== X passed in 0.Xs ==========================
```

## Basic Usage

### Starting the App

```bash
python src/todo.py
```

You'll see:
```
Welcome to Todo Console App (Phase 0)
Type 'help' for available commands.
>
```

The `>` prompt means the app is ready for your command.

### Your First Task

**Create a task**:
```
> add Buy groceries
Task added: Buy groceries
>
```

**View your tasks**:
```
> list
Your tasks:
1. [ ] Buy groceries
>
```

**Mark it complete**:
```
> complete 1
Task completed: Buy groceries
>
```

**Check the list again**:
```
> list
Your tasks:
1. [✓] Buy groceries
>
```

**Exit the app**:
```
> exit
Goodbye!
```

## All Available Commands

### `add <description>`
Create a new task with the given description.

**Example**:
```
> add Buy groceries
Task added: Buy groceries
>
```

**Tips**:
- Description can be 1-500 characters
- Leading/trailing spaces are automatically removed
- You can use any printable characters

---

### `list`
Display all your tasks.

**Example**:
```
> list
Your tasks:
1. [ ] Buy groceries
2. [✓] Complete project report
3. [ ] Call dentist
>
```

**Legend**:
- `[ ]` = Pending task
- `[✓]` = Completed task
- Number = Task ID (use with `complete` or `delete`)

**No tasks?**
```
> list
No tasks yet. Use 'add <description>' to create your first task.
>
```

---

### `complete <id>`
Mark a task as done.

**Example**:
```
> complete 2
Task completed: Complete project report
>
```

**Tips**:
- Use the task ID from the `list` command
- Completing an already-completed task is safe (no error)
- Completed tasks stay in your list

---

### `delete <id>`
Remove a task from your list.

**Example**:
```
> delete 3
Task deleted: Call dentist
>
```

**Tips**:
- Once deleted, the task is gone (no undo in Phase 0)
- Task IDs don't change after deletion (gaps are normal)

---

### `help`
Show all available commands.

**Example**:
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

---

### `exit` or `quit`
Close the application.

**Example**:
```
> exit
Goodbye!
```

**Tip**: You can also press `Ctrl+C` to exit gracefully.

## Common Workflows

### Morning Task Planning

```bash
$ python src/todo.py
> add Review emails
Task added: Review emails
> add Team standup at 10am
Task added: Team standup at 10am
> add Finish project proposal
Task added: Finish project proposal
> list
Your tasks:
1. [ ] Review emails
2. [ ] Team standup at 10am
3. [ ] Finish project proposal
> exit
Goodbye!
```

### Checking Off Completed Work

```bash
$ python src/todo.py
> list
Your tasks:
1. [ ] Review emails
2. [ ] Team standup at 10am
3. [ ] Finish project proposal
> complete 1
Task completed: Review emails
> complete 2
Task completed: Team standup at 10am
> list
Your tasks:
1. [✓] Review emails
2. [✓] Team standup at 10am
3. [ ] Finish project proposal
> exit
Goodbye!
```

### Cleaning Up Completed Tasks

```bash
$ python src/todo.py
> list
Your tasks:
1. [✓] Review emails
2. [✓] Team standup at 10am
3. [ ] Finish project proposal
> delete 1
Task deleted: Review emails
> delete 2
Task deleted: Team standup at 10am
> list
Your tasks:
3. [ ] Finish project proposal
> exit
Goodbye!
```

## Error Handling Examples

### Empty Description

```
> add
Error: Task description cannot be empty
>
```

**Fix**: Provide a description after `add`.

---

### Invalid Task ID

```
> complete 99
Error: Task 99 not found
>
```

**Fix**: Use `list` to see valid task IDs.

---

### Unknown Command

```
> save
Error: Unknown command 'save'. Type 'help' for available commands.
>
```

**Fix**: Use `help` to see available commands. (Note: `save` is not available in Phase 0 - no persistence.)

---

### Non-Numeric ID

```
> delete abc
Error: Invalid task ID 'abc'. Must be a number.
>
```

**Fix**: Use numeric task ID from `list` command.

## Limitations & Phase 0 Constraints

**What Phase 0 DOES NOT support**:

❌ **No Persistence**: Tasks are lost when you exit the app. Each session starts fresh.

❌ **No Editing**: You can't edit a task description. Delete and re-add instead.

❌ **No Priorities**: All tasks are equal priority.

❌ **No Due Dates**: No date/time tracking.

❌ **No Categories/Tags**: No way to organize tasks beyond the list.

❌ **No Search**: No filtering or searching tasks.

❌ **No Undo**: Deletions are permanent (until you exit, then everything's gone anyway!).

**These features are planned for future phases**:
- **Phase I**: Persistence (save/load between sessions)
- **Phase II**: Web interface and API
- **Phase III**: AI-powered natural language commands
- **Phase IV**: Advanced features (priorities, due dates, categories)
- **Phase V**: Cloud deployment with full scalability

## Troubleshooting

### "Command not found: python"

**Problem**: Python is not installed or not in your PATH.

**Solution**:
1. Install Python 3.11+ from [python.org](https://www.python.org/downloads/)
2. During installation, check "Add Python to PATH"
3. Restart your terminal

**Alternative**: Try `python3` instead of `python`:
```bash
python3 src/todo.py
```

---

### "No module named 'todo'"

**Problem**: Running from wrong directory.

**Solution**: Make sure you're in the repository root (where `src/` folder is):
```bash
cd <repository-root>
ls src/  # Should show: todo.py
python src/todo.py
```

---

### "SyntaxError" or "Invalid syntax"

**Problem**: Python version too old (< 3.11).

**Solution**:
```bash
python --version
```
If version is < 3.11, upgrade Python or use `python3.11` explicitly:
```bash
python3.11 src/todo.py
```

---

### App crashes with stack trace

**Problem**: Unexpected bug (should not happen if following spec).

**Solution**:
1. Note the error message
2. Check if input was unusual (very long text, special characters)
3. Report as a bug with reproduction steps

---

### Tasks disappear after exiting

**Not a bug!** Phase 0 has no persistence. This is intentional per spec (A-004).

**Workaround**: Keep the app running in a terminal window during your work session.

**Future**: Phase I will add save/load functionality.

## Tips & Best Practices

**💡 Keep the app running**: Since there's no persistence, keep the terminal window open all day. Your tasks stay until you exit.

**💡 Use descriptive task names**: "Buy groceries" is better than "Buy" or "Groceries".

**💡 Complete before deleting**: Mark tasks complete first, so you see what you accomplished. Delete completed tasks at end of day/week.

**💡 One app per project**: Run multiple instances in different terminals for different contexts (work tasks, personal tasks, etc.).

**💡 Note task IDs**: When you see a task you want to complete later, remember its ID. Saves time instead of listing every time.

**💡 Use help often**: Forgot a command? Type `help`.

## For Developers

### Running Tests

**All tests**:
```bash
pytest
```

**Specific test file**:
```bash
pytest tests/test_task.py
```

**With coverage**:
```bash
pytest --cov=src --cov-report=html
```

**Verbose output**:
```bash
pytest -v
```

### Linting

**Check code style**:
```bash
ruff check src/ tests/
```

**Auto-fix issues**:
```bash
ruff check --fix src/ tests/
```

### Type Checking

**Check types**:
```bash
mypy src/
```

### Project Structure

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
├── requirements-dev.txt     # Development dependencies
├── README.md                # Project overview
└── .gitignore              # Git ignore patterns
```

## Next Steps

**After mastering Phase 0**:
1. ⏳ **Phase I**: Learn about persistence (saving tasks between sessions)
2. 🌐 **Phase II**: Explore the web interface and API
3. 🤖 **Phase III**: Try natural language commands ("Add buy milk to my list")
4. 📊 **Phase IV**: Use advanced features (priorities, due dates, reminders)
5. ☁️ **Phase V**: Deploy to cloud for access anywhere

**Provide feedback**: Found a bug? Have a feature request? See contributing guidelines in the main README.

## Quick Reference Card

```
COMMANDS:
  add <description>  - Create task
  list               - Show all tasks
  complete <id>      - Mark done
  delete <id>        - Remove task
  help               - Show commands
  exit / quit        - Close app

SHORTCUTS:
  Ctrl+C            - Exit app

TASK STATUS:
  [ ]               - Pending
  [✓]               - Completed

REMEMBER:
  • No persistence (tasks lost on exit)
  • IDs don't change after deletion
  • Max 500 characters per description
  • Type 'help' when lost
```

---

**Version**: 1.0.0 (Phase 0)
**Last Updated**: 2026-01-03
**Questions?**: See main README or open an issue
