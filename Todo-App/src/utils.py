"""Validation and formatting utilities for Phase I Console App."""
import time


def validate_title(title: str) -> tuple[bool, str]:
    """Validate task title.

    Returns:
        (is_valid, error_message)
    """
    stripped = title.strip()

    if not stripped:
        return False, "Task title cannot be empty."

    if len(stripped) > 500:
        return False, "Title too long. Maximum 500 characters allowed."

    return True, ""


def validate_description(description: str) -> tuple[bool, str]:
    """Validate task description.

    Returns:
        (is_valid, error_message)
    """
    if len(description) > 2000:
        return False, "Description too long. Maximum 2000 characters allowed."

    return True, ""


def validate_task_id(id_str: str) -> tuple[int | None, str]:
    """Validate and parse task ID.

    Returns:
        (task_id, error_message)
    """
    try:
        task_id = int(id_str.strip())
        if task_id <= 0:
            return None, "Task ID must be a positive integer."
        return task_id, ""
    except ValueError:
        return None, "Invalid input. Please enter a number."
    except AttributeError:
        return None, "Invalid input. Please enter a number."


def format_task_display(task: 'Task') -> str:
    """Format a task for display in the task list."""
    status_indicator = task.get_status_indicator()
    description_text = f"        Description: {task.description}" if task.description else "        No description"

    return f"[ID: {task.id}] {status_indicator} {task.title}\n{description_text}\n        Created: {task.created_at}"


def display_menu():
    """Display the main menu with all options."""
    print("\n=== Todo Console App ===")
    print("1. Create Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Complete")
    print("6. Mark Incomplete")
    print("7. Help")
    print("8. Clear Tasks")
    print("9. Exit\n")


def display_help():
    """Display help menu with all commands."""
    print("\n=== Todo App Help ===")
    print("\nTask Management:")
    print("  1. Create Task      - Create a new task with title and optional description")
    print("  2. View All Tasks   - Display all tasks with status indicators")
    print("  3. Update Task      - Update title and/or description of existing task")
    print("  4. Delete Task      - Remove a task from your list")
    print("\nStatus Management:")
    print("  5. Mark Complete    - Mark a task as completed")
    print("  6. Mark Incomplete  - Mark a task as pending")
    print("\nSystem:")
    print("  7. Help             - Display this help menu")
    print("  8. Clear Tasks      - Remove all tasks and reset")
    print("  9. Exit             - Exit the application")
    print("\nTask IDs: Auto-incrementing integers (1, 2, 3...)")
    print("Status: ✓ = completed, ○ = pending\n")


def pause_for_readability():
    """Brief pause for better readability."""
    time.sleep(0.5)
