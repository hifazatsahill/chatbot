import pytest
from sqlmodel import create_engine, Session
from backend.src.services.task import (
    get_tasks_by_user_id,
    get_task_by_id,
    create_task_for_user,
    update_task,
    delete_task,
    toggle_task_completion
)
from backend.src.models.task import TaskCreate
from backend.src.models.user import UserCreate
from backend.src.services.auth import create_user
from backend.src.core.database import get_session


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine("sqlite:///:memory:", echo=True)
    with Session(engine) as session:
        yield session


def test_create_task_for_user(session):
    """Test creating a task for a user"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Test Task", description="Test Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    assert created_task.title == "Test Task"
    assert created_task.description == "Test Description"
    assert created_task.completed == False
    assert created_task.user_id == user.id


def test_get_tasks_by_user_id(session):
    """Test getting tasks for a specific user"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Test Task", description="Test Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    # Get tasks for the user
    tasks = get_tasks_by_user_id(session, user.id)

    assert len(tasks) == 1
    assert tasks[0].id == created_task.id
    assert tasks[0].user_id == user.id


def test_get_task_by_id(session):
    """Test getting a specific task by ID for a user"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Test Task", description="Test Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    # Get the specific task
    retrieved_task = get_task_by_id(session, created_task.id, user.id)

    assert retrieved_task is not None
    assert retrieved_task.id == created_task.id
    assert retrieved_task.title == "Test Task"


def test_update_task(session):
    """Test updating a task"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Original Task", description="Original Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    # Update the task
    updated_data = {"title": "Updated Task", "completed": True}
    updated_task = update_task(session, created_task.id, updated_data, user.id)

    assert updated_task is not None
    assert updated_task.title == "Updated Task"
    assert updated_task.completed == True


def test_delete_task(session):
    """Test deleting a task"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Test Task", description="Test Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    # Verify the task exists
    existing_task = get_task_by_id(session, created_task.id, user.id)
    assert existing_task is not None

    # Delete the task
    success = delete_task(session, created_task.id, user.id)

    assert success is True

    # Verify the task is gone
    deleted_task = get_task_by_id(session, created_task.id, user.id)
    assert deleted_task is None


def test_toggle_task_completion(session):
    """Test toggling task completion status"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    # Create a task for the user
    task_data = TaskCreate(title="Test Task", description="Test Description", completed=False)
    created_task = create_task_for_user(session, task_data, user.id)

    # Toggle the task completion status
    toggled_task = toggle_task_completion(session, created_task.id, user.id, True)

    assert toggled_task is not None
    assert toggled_task.completed == True

    # Toggle it back
    toggled_back_task = toggle_task_completion(session, created_task.id, user.id, False)

    assert toggled_back_task is not None
    assert toggled_back_task.completed == False