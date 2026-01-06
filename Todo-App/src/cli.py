"""CLI interface and command handlers for Phase I Console App."""
import sys
import utils
from task_store import TaskStore
from utils import (
    display_help,
    display_menu,
    format_task_display,
    validate_title,
    validate_description,
    validate_task_id,
    pause_for_readability
)


class CLI:
    """Interactive CLI interface for task management."""

    def __init__(self, store: TaskStore):
        """Initialize CLI with TaskStore instance."""
        self.store = store

    def handle_create_task(self):
        """Handle task creation with validation."""
        print("\n--- Create New Task ---")

        # Get and validate title
        title = input("Enter task title: ").strip()
        is_valid, error = utils.validate_title(title)
        if not is_valid:
            print(f"✗ {error}")
            return

        # Get and validate description (optional)
        description = input("Enter task description (optional, press Enter to skip): ").strip()
        is_valid, error = utils.validate_description(description)
        if not is_valid:
            print(f"✗ {error}")
            return

        # Add task to store
        task = self.store.add_task(title, description)
        print(f"✓ Task created successfully! ID: {task.id}")
        pause_for_readability()

    def handle_view_tasks(self):
        """Handle view all tasks with formatted display."""
        print("\n--- Your Tasks ---")

        if self.store.is_empty():
            print("No tasks found. Create your first task to get started!")
        else:
            tasks = self.store.list_tasks()
            for task in tasks:
                print(format_task_display(task))
            print(f"\nTotal tasks: {self.store.count()} ({sum(1 for t in tasks if t.is_complete())} completed, {sum(1 for t in tasks if not t.is_complete())} pending)")
        pause_for_readability()

    def handle_update_task(self):
        """Handle task update with optional fields."""
        print("\n--- Update Task ---")

        # Get and validate task ID
        id_str = input("Enter task ID to update: ")
        task_id, error = validate_task_id(id_str)
        if task_id is None:
            print(f"✗ {error}")
            return

        # Check if task exists
        task = self.store.get_task(task_id)
        if not task:
            print(f"✗ Task not found with ID: {task_id}")
            return

        # Get new title (optional)
        new_title = input(f"Enter new title (press Enter to keep current): ").strip()
        if new_title:
            is_valid, error = validate_title(new_title)
            if not is_valid:
                print(f"✗ {error}")
                return

        # Get new description (optional)
        new_description = input("Enter new description (press Enter to keep current): ").strip()
        if new_description:
            is_valid, error = validate_description(new_description)
            if not is_valid:
                print(f"✗ {error}")
                return

        # Update task
        if self.store.update_task(task_id, title=new_title if new_title else None,
            description=new_description if new_description else None):
            print("✓ Task updated successfully!")
        else:
            print("✗ Task not found with ID: {task_id}")

        pause_for_readability()

    def handle_delete_task(self):
        """Handle task deletion with confirmation."""
        print("\n--- Delete Task ---")

        # Get and validate task ID
        id_str = input("Enter task ID to delete: ")
        task_id, error = validate_task_id(id_str)
        if task_id is None:
            print(f"✗ {error}")
            return

        # Check if task exists
        task = self.store.get_task(task_id)
        if not task:
            print(f"✗ Task not found with ID: {task_id}")
            return

        # Confirm deletion
        confirmation = input(f"Are you sure you want to delete task {task_id}? (y/n): ").strip().lower()
        if confirmation not in ['y', 'yes']:
            print("✗ Operation cancelled.")
            return

        # Delete task
        if self.store.delete_task(task_id):
            print("✓ Task deleted successfully!")
        else:
            print(f"✗ Task not found with ID: {task_id}")

        pause_for_readability()

    def handle_mark_complete(self):
        """Handle marking task as complete."""
        print("\n--- Mark Task as Complete ---")

        # Get and validate task ID
        id_str = input("Enter task ID to mark as complete: ")
        task_id, error = validate_task_id(id_str)
        if task_id is None:
            print(f"✗ {error}")
            return

        # Mark as complete
        if self.store.mark_complete(task_id):
            print("✓ Task marked as complete!")
        else:
            print(f"✗ Task not found with ID: {task_id}")

        pause_for_readability()

    def handle_mark_incomplete(self):
        """Handle marking task as incomplete."""
        print("\n--- Mark Task as Incomplete ---")

        # Get and validate task ID
        id_str = input("Enter task ID to mark as incomplete: ")
        task_id, error = validate_task_id(id_str)
        if task_id is None:
            print(f"✗ {error}")
            return

        # Mark as incomplete
        if self.store.mark_incomplete(task_id):
            print("✓ Task marked as incomplete!")
        else:
            print(f"✗ Task not found with ID: {task_id}")

        pause_for_readability()

    def handle_help(self):
        """Display help menu with all commands."""
        display_help()

    def handle_clear_tasks(self):
        """Handle clearing all tasks with confirmation."""
        print("\n--- Clear All Tasks ---")

        if self.store.is_empty():
            print("No tasks to clear.")
            return

        # Confirm clear all
        confirmation = input("Are you sure you want to delete ALL tasks? This cannot be undone. (y/n): ").strip().lower()
        if confirmation not in ['y', 'yes']:
            print("✗ Operation cancelled.")
            return

        # Clear all tasks
        self.store.clear_all()
        print("✓ All tasks cleared!")

        pause_for_readability()

    def handle_menu_choice(self, choice_str: str):
        """Handle menu choice and route to correct handler."""
        try:
            choice = int(choice_str.strip())
        except ValueError:
            print("✗ Invalid input. Please enter a number.")
            return

        if choice < 1 or choice > 9:
            print("✗ Invalid option. Please enter a number between 1 and 9.")
            return

        # Route to correct handler
        if choice == 1:
            self.handle_create_task()
        elif choice == 2:
            self.handle_view_tasks()
        elif choice == 3:
            self.handle_update_task()
        elif choice == 4:
            self.handle_delete_task()
        elif choice == 5:
            self.handle_mark_complete()
        elif choice == 6:
            self.handle_mark_incomplete()
        elif choice == 7:
            self.handle_help()
        elif choice == 8:
            self.handle_clear_tasks()
        elif choice == 9:
            print("\nGoodbye!")
            sys.exit(0)

    def run(self):
        """Run the main CLI application loop."""
        print("=== Todo Console App ===")
        print("Type '7' for help or '9' to exit\n")

        while True:
            try:
                display_menu()
                choice = input("\nEnter your choice (1-9): ").strip()
                self.handle_menu_choice(choice)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                sys.exit(0)
            except Exception as e:
                print(f"✗ An unexpected error occurred: {e}")
