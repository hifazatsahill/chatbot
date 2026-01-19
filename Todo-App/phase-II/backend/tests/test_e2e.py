"""
End-to-end tests for the Todo application.

These tests verify that all user stories work correctly from end to end.
"""
import pytest
from fastapi.testclient import TestClient
from backend.src.main import app
from backend.src.core.database import create_db_and_tables, engine
from backend.src.models.user import UserCreate
from backend.src.models.task import TaskCreate
from backend.src.services.auth import create_user


@pytest.fixture(scope="module")
def client():
    """Create a test client for the API."""
    with TestClient(app) as test_client:
        yield test_client


def test_complete_user_registration_and_authentication_flow(client):
    """
    Test the complete user registration and authentication flow.

    This test verifies User Story 1: User Registration and Authentication
    """
    # Register a new user
    user_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }

    response = client.post("/api/auth/register", json=user_data)
    assert response.status_code == 200

    # Verify the user was created
    user_response = response.json()
    assert user_response["email"] == "testuser@example.com"
    assert "id" in user_response
    assert "created_at" in user_response
    assert "updated_at" in user_response

    # Log in with the created user
    login_data = {
        "email": "testuser@example.com",
        "password": "securepassword123"
    }

    response = client.post("/api/auth/login", json=login_data)
    assert response.status_code == 200

    # Verify the login response
    login_response = response.json()
    assert "access_token" in login_response
    assert login_response["token_type"] == "bearer"
    assert "user" in login_response
    assert login_response["user"]["email"] == "testuser@example.com"


def test_todo_management_flow(client):
    """
    Test the complete todo management flow for an authenticated user.

    This test verifies User Story 2: Personal Todo Management
    """
    # First, register and authenticate a user to get a token
    user_data = {
        "email": "todotest@example.com",
        "password": "password123"
    }

    # Register user
    register_response = client.post("/api/auth/register", json=user_data)
    assert register_response.status_code == 200
    user = register_response.json()

    # Login to get token
    login_data = {
        "email": "todotest@example.com",
        "password": "password123"
    }

    login_response = client.post("/api/auth/login", json=login_data)
    assert login_response.status_code == 200
    token = login_response.json()["access_token"]

    # Add authentication header
    headers = {"Authorization": f"Bearer {token}"}

    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task"
    }

    response = client.post(f"/api/{user['id']}/tasks", json=task_data, headers=headers)
    assert response.status_code == 200

    created_task = response.json()
    assert created_task["title"] == "Test Task"
    assert created_task["description"] == "This is a test task"
    assert created_task["completed"] == False
    assert created_task["user_id"] == user["id"]

    # Get the task
    task_id = created_task["id"]
    response = client.get(f"/api/{user['id']}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200

    retrieved_task = response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == "Test Task"

    # Update the task
    update_data = {
        "title": "Updated Task",
        "completed": True
    }

    response = client.put(f"/api/{user['id']}/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200

    updated_task = response.json()
    assert updated_task["title"] == "Updated Task"
    assert updated_task["completed"] == True

    # Toggle task completion
    completion_data = {"completed": False}
    response = client.patch(f"/api/{user['id']}/tasks/{task_id}/complete",
                           json=completion_data, headers=headers)
    assert response.status_code == 200

    toggled_task = response.json()
    assert toggled_task["completed"] == False

    # Get all tasks for the user
    response = client.get(f"/api/{user['id']}/tasks", headers=headers)
    assert response.status_code == 200

    tasks = response.json()
    assert len(tasks) == 1
    assert tasks[0]["id"] == task_id
    assert tasks[0]["title"] == "Updated Task"

    # Delete the task
    response = client.delete(f"/api/{user['id']}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200

    # Verify the task is deleted
    response = client.get(f"/api/{user['id']}/tasks/{task_id}", headers=headers)
    assert response.status_code == 404


def test_data_isolation_between_users(client):
    """
    Test that users can only access their own tasks.

    This test verifies User Story 3: Secure Data Isolation
    """
    # Create first user
    user1_data = {
        "email": "user1@example.com",
        "password": "password123"
    }

    response1 = client.post("/api/auth/register", json=user1_data)
    assert response1.status_code == 200
    user1 = response1.json()

    # Login as first user
    login1_response = client.post("/api/auth/login", json=user1_data)
    assert login1_response.status_code == 200
    token1 = login1_response.json()["access_token"]
    headers1 = {"Authorization": f"Bearer {token1}"}

    # Create second user
    user2_data = {
        "email": "user2@example.com",
        "password": "password123"
    }

    response2 = client.post("/api/auth/register", json=user2_data)
    assert response2.status_code == 200
    user2 = response2.json()

    # Login as second user
    login2_response = client.post("/api/auth/login", json=user2_data)
    assert login2_response.status_code == 200
    token2 = login2_response.json()["access_token"]
    headers2 = {"Authorization": f"Bearer {token2}"}

    # User 1 creates a task
    task1_data = {
        "title": "User 1 Task",
        "description": "Task for user 1"
    }

    response = client.post(f"/api/{user1['id']}/tasks", json=task1_data, headers=headers1)
    assert response.status_code == 200
    task1 = response.json()

    # User 2 creates a task
    task2_data = {
        "title": "User 2 Task",
        "description": "Task for user 2"
    }

    response = client.post(f"/api/{user2['id']}/tasks", json=task2_data, headers=headers2)
    assert response.status_code == 200
    task2 = response.json()

    # Verify User 1 can only see their own task
    response = client.get(f"/api/{user1['id']}/tasks", headers=headers1)
    assert response.status_code == 200
    user1_tasks = response.json()
    assert len(user1_tasks) == 1
    assert user1_tasks[0]["id"] == task1["id"]
    assert user1_tasks[0]["title"] == "User 1 Task"

    # Verify User 2 can only see their own task
    response = client.get(f"/api/{user2['id']}/tasks", headers=headers2)
    assert response.status_code == 200
    user2_tasks = response.json()
    assert len(user2_tasks) == 1
    assert user2_tasks[0]["id"] == task2["id"]
    assert user2_tasks[0]["title"] == "User 2 Task"

    # Try to access another user's task (should fail)
    response = client.get(f"/api/{user1['id']}/tasks/{task2['id']}", headers=headers1)
    # This should fail because user1 is trying to access user2's task
    # Note: The exact status code depends on implementation, could be 403 or 404
    # For our implementation, it should return 404 since the task exists but doesn't belong to the user
    assert response.status_code in [403, 404]

    response = client.get(f"/api/{user2['id']}/tasks/{task1['id']}", headers=headers2)
    # Same here
    assert response.status_code in [403, 404]