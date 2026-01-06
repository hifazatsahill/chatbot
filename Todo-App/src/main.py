"""Main application entry point for Phase I Console App."""
import sys
from cli import CLI
from task_store import TaskStore

def main():
    """Main application loop with menu and keyboard interrupt handling."""
    # Set UTF-8 encoding for Windows console
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

    # Initialize TaskStore
    store = TaskStore()

    # Initialize CLI interface
    cli = CLI(store)

    # Run the CLI application
    cli.run()


if __name__ == "__main__":
    main()
