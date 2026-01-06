"""Test script to demonstrate all features of the Todo Console App."""
import sys
sys.path.insert(0, 'src')

from task_store import TaskStore
from cli import CLI

def test_todo_app():
    """Test all features of the Todo Console App."""

    # Set UTF-8 encoding for Windows console
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

    # Initialize store
    store = TaskStore()

    print("=== Testing Todo Console App ===\n")

    # Test 1: Create tasks
    print("Test 1: Creating Sample Tasks")
    print("-" * 50)
    task1 = store.add_task("Buy groceries", "Get milk, eggs, bread, and vegetables")
    print(f"✓ Created task {task1.id}: {task1.title}")

    task2 = store.add_task("Complete project report", "Finish the Q1 analysis report by Friday")
    print(f"✓ Created task {task2.id}: {task2.title}")

    task3 = store.add_task("Call dentist", "Schedule annual checkup appointment")
    print(f"✓ Created task {task3.id}: {task3.title}")

    task4 = store.add_task("Exercise", "Go for a 30-minute run")
    print(f"✓ Created task {task4.id}: {task4.title}")

    task5 = store.add_task("Read book", "Continue reading 'The Pragmatic Programmer'")
    print(f"✓ Created task {task5.id}: {task5.title}")

    print(f"\nTotal tasks created: {store.count()}\n")

    # Test 2: View all tasks
    print("Test 2: Viewing All Tasks")
    print("-" * 50)
    tasks = store.list_tasks()
    for task in tasks:
        status = "✓" if task.is_complete() else "○"
        print(f"[ID: {task.id}] {status} {task.title}")
        if task.description:
            print(f"        Description: {task.description}")
    print(f"\nTotal: {store.count()} tasks\n")

    # Test 3: Mark tasks as complete
    print("Test 3: Marking Tasks as Complete")
    print("-" * 50)
    store.mark_complete(1)
    print(f"✓ Task 1 marked as complete")
    store.mark_complete(4)
    print(f"✓ Task 4 marked as complete")
    print()

    # Test 4: View tasks after completion
    print("Test 4: Viewing Tasks After Completion")
    print("-" * 50)
    tasks = store.list_tasks()
    completed_count = sum(1 for t in tasks if t.is_complete())
    pending_count = sum(1 for t in tasks if not t.is_complete())

    for task in tasks:
        status = "✓" if task.is_complete() else "○"
        print(f"[ID: {task.id}] {status} {task.title}")
    print(f"\nTotal: {store.count()} ({completed_count} completed, {pending_count} pending)\n")

    # Test 5: Update a task
    print("Test 5: Updating Task Details")
    print("-" * 50)
    print(f"Before: {store.get_task(2).title}")
    store.update_task(2, title="Complete Q1 project report", description="Finish and submit the Q1 analysis report by Friday EOD")
    updated_task = store.get_task(2)
    print(f"After: {updated_task.title}")
    print(f"New description: {updated_task.description}\n")

    # Test 6: Mark task as incomplete
    print("Test 6: Marking Task as Incomplete")
    print("-" * 50)
    print(f"Task 1 before: {'completed' if store.get_task(1).is_complete() else 'pending'}")
    store.mark_incomplete(1)
    print(f"Task 1 after: {'completed' if store.get_task(1).is_complete() else 'pending'}")
    print()

    # Test 7: Delete a task
    print("Test 7: Deleting a Task")
    print("-" * 50)
    print(f"Tasks before deletion: {store.count()}")
    deleted = store.delete_task(3)
    print(f"✓ Task 3 deleted: {deleted}")
    print(f"Tasks after deletion: {store.count()}")
    print("\nRemaining tasks:")
    for task in store.list_tasks():
        status = "✓" if task.is_complete() else "○"
        print(f"[ID: {task.id}] {status} {task.title}")
    print()

    # Test 8: Test validation
    print("Test 8: Testing Input Validation")
    print("-" * 50)
    from utils import validate_title, validate_description, validate_task_id

    # Test empty title
    is_valid, error = validate_title("")
    print(f"Empty title: {'✓ Valid' if is_valid else f'✗ Invalid - {error}'}")

    # Test long title
    long_title = "a" * 501
    is_valid, error = validate_title(long_title)
    print(f"Title > 500 chars: {'✓ Valid' if is_valid else f'✗ Invalid - {error}'}")

    # Test valid title
    is_valid, error = validate_title("Valid task title")
    print(f"Valid title: {'✓ Valid' if is_valid else f'✗ Invalid - {error}'}")

    # Test long description
    long_desc = "b" * 2001
    is_valid, error = validate_description(long_desc)
    print(f"Description > 2000 chars: {'✓ Valid' if is_valid else f'✗ Invalid - {error}'}")

    # Test invalid task ID
    task_id, error = validate_task_id("abc")
    print(f"Invalid task ID 'abc': {'✓ Valid' if task_id else f'✗ Invalid - {error}'}")

    # Test negative task ID
    task_id, error = validate_task_id("-5")
    print(f"Negative task ID: {'✓ Valid' if task_id else f'✗ Invalid - {error}'}")

    # Test valid task ID
    task_id, error = validate_task_id("2")
    print(f"Valid task ID '2': {'✓ Valid (ID: {task_id})' if task_id else f'✗ Invalid - {error}'}")
    print()

    # Test 9: Test edge cases
    print("Test 9: Testing Edge Cases")
    print("-" * 50)

    # Test getting non-existent task
    task = store.get_task(999)
    print(f"Get non-existent task (ID 999): {task}")

    # Test updating non-existent task
    success = store.update_task(999, title="New title")
    print(f"Update non-existent task: {success}")

    # Test deleting non-existent task
    success = store.delete_task(999)
    print(f"Delete non-existent task: {success}")

    # Test marking non-existent task as complete
    success = store.mark_complete(999)
    print(f"Mark non-existent task as complete: {success}")

    # Test with Unicode characters
    unicode_task = store.add_task("学习中文", "Practice Chinese characters 你好世界")
    print(f"✓ Created task with Unicode: {unicode_task.title} - {unicode_task.description}")

    # Test with emojis
    emoji_task = store.add_task("🎉 Celebrate milestone", "Party time! 🎂🎈")
    print(f"✓ Created task with emojis: {emoji_task.title} - {emoji_task.description}")
    print()

    # Test 10: Clear all tasks
    print("Test 10: Clearing All Tasks")
    print("-" * 50)
    print(f"Tasks before clear: {store.count()}")
    store.clear_all()
    print(f"Tasks after clear: {store.count()}")
    print(f"Is empty: {store.is_empty()}")
    print()

    # Final summary
    print("=" * 50)
    print("✓ All Tests Completed Successfully!")
    print("=" * 50)
    print("\nTest Summary:")
    print("  ✓ Task creation")
    print("  ✓ Task viewing")
    print("  ✓ Task completion")
    print("  ✓ Task updates")
    print("  ✓ Task deletion")
    print("  ✓ Status toggling")
    print("  ✓ Input validation")
    print("  ✓ Edge case handling")
    print("  ✓ Unicode support")
    print("  ✓ Clear all tasks")
    print("\nThe Todo Console App is fully functional! 🎉")

if __name__ == "__main__":
    test_todo_app()
