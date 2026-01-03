"""Phase 0 Console Todo App - In-memory task manager."""

import signal
import sys
from dataclasses import dataclass

# Set UTF-8 encoding for Windows console
if sys.platform == "win32":
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")


@dataclass
class Task:
    """Represents a single todo item."""

    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate and normalize task data after initialization."""
        # Trim whitespace
        self.description = self.description.strip()

        # Validate description
        if not self.description:
            raise ValueError("Task description cannot be empty")
        if len(self.description) > 500:
            raise ValueError("Task description cannot exceed 500 characters")

    def mark_complete(self) -> None:
        """Mark this task as completed."""
        self.completed = True

    def display_description(self) -> str:
        """Return description truncated to 100 chars for display."""
        if len(self.description) <= 100:
            return self.description
        return self.description[:97] + "..."

    def __str__(self) -> str:
        """String representation for list display."""
        status = "[✓]" if self.completed else "[ ]"
        return f"{self.id}. {status} {self.display_description()}"


class TaskManager:
    """Manages in-memory task storage and operations."""

    def __init__(self) -> None:
        """Initialize empty task list and ID counter."""
        self.tasks: list[Task] = []
        self.next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Create and store a new task.

        Args:
            description: Task description text

        Returns:
            The newly created Task object

        Raises:
            ValueError: If description is invalid
        """
        task = Task(id=self.next_id, description=description)
        self.tasks.append(task)
        self.next_id += 1
        return task

    def get_all_tasks(self) -> list[Task]:
        """Return all tasks.

        Returns:
            Copy of the tasks list
        """
        return self.tasks.copy()

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Find task by ID.

        Args:
            task_id: Numeric task identifier

        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> bool:
        """Mark task as complete.

        Args:
            task_id: Numeric task identifier

        Returns:
            True if task found and completed, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Remove task from storage.

        Args:
            task_id: Numeric task identifier

        Returns:
            True if task found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            return True
        return False


def signal_handler(sig: int, frame: object) -> None:
    """Handle Ctrl+C signal for graceful exit.

    Args:
        sig: Signal number
        frame: Current stack frame
    """
    print("\nGoodbye!")
    sys.exit(0)


# Register signal handler
signal.signal(signal.SIGINT, signal_handler)


def parse_command(input_line: str) -> tuple[str, str]:
    """Parse user input into command and arguments.

    Args:
        input_line: Raw input from user

    Returns:
        Tuple of (command, arguments)
    """
    input_line = input_line.strip()
    if not input_line:
        return ("", "")

    parts = input_line.split(maxsplit=1)
    command = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    return (command, args)


def validate_description(desc: str) -> str:
    """Validate and normalize task description.

    Args:
        desc: Raw description input

    Returns:
        Cleaned description

    Raises:
        ValueError: If description is invalid
    """
    cleaned = desc.strip()
    if not cleaned:
        raise ValueError("Error: Task description cannot be empty")
    if len(cleaned) > 500:
        raise ValueError("Error: Task description cannot exceed 500 characters")
    return cleaned


def handle_add(task_manager: TaskManager, args: str) -> None:
    """Handle 'add' command.

    Args:
        task_manager: TaskManager instance
        args: Task description from user input
    """
    try:
        description = validate_description(args)
        task = task_manager.add_task(description)
        print(f"Task added: {task.description}")
    except ValueError as e:
        print(str(e))


def validate_task_id(id_str: str, task_manager: TaskManager) -> int:
    """Validate task ID from user input.

    Args:
        id_str: Task ID string from user
        task_manager: TaskManager instance to check existence

    Returns:
        Validated task ID

    Raises:
        ValueError: If ID is invalid or task not found
    """
    if not id_str:
        raise ValueError("Error: Task ID required")

    try:
        task_id = int(id_str)
    except ValueError:
        raise ValueError(f"Error: Invalid task ID '{id_str}'. Must be a number.") from None

    if task_id < 1:
        raise ValueError(f"Error: Invalid task ID {task_id}. Must be positive.")

    if not task_manager.get_task_by_id(task_id):
        raise ValueError(f"Error: Task {task_id} not found")

    return task_id


def handle_list(task_manager: TaskManager) -> None:
    """Handle 'list' command.

    Args:
        task_manager: TaskManager instance
    """
    tasks = task_manager.get_all_tasks()
    if not tasks:
        print("No tasks yet. Use 'add <description>' to create your first task.")
        return

    print("Your tasks:")
    for task in tasks:
        print(task)


def handle_complete(task_manager: TaskManager, args: str) -> None:
    """Handle 'complete' command.

    Args:
        task_manager: TaskManager instance
        args: Task ID from user input
    """
    try:
        task_id = validate_task_id(args, task_manager)
        task = task_manager.get_task_by_id(task_id)
        if task:
            task_manager.complete_task(task_id)
            print(f"Task completed: {task.description}")
    except ValueError as e:
        print(str(e))


def handle_delete(task_manager: TaskManager, args: str) -> None:
    """Handle 'delete' command.

    Args:
        task_manager: TaskManager instance
        args: Task ID from user input
    """
    try:
        task_id = validate_task_id(args, task_manager)
        task = task_manager.get_task_by_id(task_id)
        if task:
            description = task.description
            task_manager.delete_task(task_id)
            print(f"Task deleted: {description}")
    except ValueError as e:
        print(str(e))


def handle_help() -> None:
    """Handle 'help' command - display available commands."""
    print("Available commands:")
    print("  add <description>  - Create a new task")
    print("  list               - Display all tasks")
    print("  complete <id>      - Mark a task as complete")
    print("  delete <id>        - Remove a task")
    print("  help               - Show this help message")
    print("  exit, quit         - Exit the application")


def main_loop(task_manager: TaskManager) -> None:
    """Main REPL loop for interactive command processing.

    Args:
        task_manager: TaskManager instance
    """
    # Display welcome message
    print("Welcome to Todo Console App (Phase 0)")
    print("Type 'help' for available commands.")

    while True:
        # Display command prompt
        try:
            user_input = input("> ")
        except EOFError:
            print("\nGoodbye!")
            break

        # Handle empty lines
        if not user_input.strip():
            continue

        # Parse command
        command, args = parse_command(user_input)

        # Dispatch commands
        if command == "add":
            handle_add(task_manager, args)
        elif command == "list":
            handle_list(task_manager)
        elif command == "complete":
            handle_complete(task_manager, args)
        elif command == "delete":
            handle_delete(task_manager, args)
        elif command == "help":
            handle_help()
        elif command in ("exit", "quit"):
            print("Goodbye!")
            break
        else:
            print(f"Error: Unknown command '{command}'. Type 'help' for available commands.")


def main() -> None:
    """Entry point for the application."""
    task_manager = TaskManager()
    main_loop(task_manager)


if __name__ == "__main__":
    main()
