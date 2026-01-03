"""Manual test script to validate all user stories."""

import sys
from io import StringIO

# Add src to path
sys.path.insert(0, "src")

from todo import TaskManager, Task


def test_user_story_1():
    """Test US1: Create and list tasks."""
    print("Testing User Story 1: Create and list tasks...")
    tm = TaskManager()

    # Add tasks
    task1 = tm.add_task("Buy groceries")
    assert task1.id == 1
    assert task1.description == "Buy groceries"
    assert not task1.completed

    task2 = tm.add_task("Write report")
    assert task2.id == 2

    # List tasks
    tasks = tm.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].description == "Buy groceries"
    assert tasks[1].description == "Write report"

    print("✓ User Story 1 passed")


def test_user_story_2():
    """Test US2: Mark tasks complete."""
    print("Testing User Story 2: Mark tasks complete...")
    tm = TaskManager()

    task = tm.add_task("Complete assignment")
    assert not task.completed

    # Complete the task
    result = tm.complete_task(1)
    assert result
    assert task.completed

    # Try to complete non-existent task
    result = tm.complete_task(999)
    assert not result

    print("✓ User Story 2 passed")


def test_user_story_3():
    """Test US3: Delete tasks."""
    print("Testing User Story 3: Delete tasks...")
    tm = TaskManager()

    tm.add_task("Task 1")
    tm.add_task("Task 2")
    tm.add_task("Task 3")

    assert len(tm.get_all_tasks()) == 3

    # Delete task 2
    result = tm.delete_task(2)
    assert result
    assert len(tm.get_all_tasks()) == 2

    # Verify task 2 is gone
    assert tm.get_task_by_id(2) is None

    # Verify other tasks still exist
    assert tm.get_task_by_id(1) is not None
    assert tm.get_task_by_id(3) is not None

    # Try to delete non-existent task
    result = tm.delete_task(999)
    assert not result

    print("✓ User Story 3 passed")


def test_task_validation():
    """Test task validation."""
    print("Testing task validation...")

    # Test empty description
    try:
        Task(1, "")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    # Test whitespace-only description
    try:
        Task(1, "   ")
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot be empty" in str(e)

    # Test description too long
    try:
        Task(1, "x" * 501)
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert "cannot exceed 500" in str(e)

    # Test whitespace trimming
    task = Task(1, "  trimmed  ")
    assert task.description == "trimmed"

    # Test display truncation
    task = Task(1, "x" * 150)
    assert len(task.display_description()) == 100
    assert task.display_description().endswith("...")

    print("✓ Task validation passed")


def test_display_format():
    """Test task display format."""
    print("Testing display format...")

    # Incomplete task
    task = Task(1, "Buy milk")
    assert str(task) == "1. [ ] Buy milk"

    # Completed task
    task.mark_complete()
    assert str(task) == "1. [✓] Buy milk"

    # Long description truncation
    task = Task(2, "x" * 150)
    output = str(task)
    assert output.startswith("2. [ ]")
    assert "..." in output

    print("✓ Display format passed")


def main():
    """Run all tests."""
    print("=" * 60)
    print("Running manual validation tests...")
    print("=" * 60)

    try:
        test_user_story_1()
        test_user_story_2()
        test_user_story_3()
        test_task_validation()
        test_display_format()

        print("\n" + "=" * 60)
        print("✓ All tests passed!")
        print("=" * 60)
        return 0
    except AssertionError as e:
        print(f"\n✗ Test failed: {e}")
        return 1
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
