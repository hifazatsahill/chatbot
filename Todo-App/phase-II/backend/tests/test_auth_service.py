import pytest
from sqlmodel import create_engine, Session
from backend.src.services.auth import create_user, authenticate_user, hash_password
from backend.src.models.user import UserCreate
from backend.src.core.database import get_session


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine("sqlite:///:memory:", echo=True)
    with Session(engine) as session:
        yield session


def test_hash_password():
    """Test that password hashing works correctly"""
    password = "test_password"
    hashed = hash_password(password)

    # Verify that the password was hashed
    assert hashed != password
    assert isinstance(hashed, str)
    assert len(hashed) > 0


def test_create_user(session):
    """Test creating a new user"""
    user_data = UserCreate(email="test@example.com", password="password123")
    user = create_user(session, user_data)

    assert user.email == "test@example.com"
    assert user.hashed_password != "password123"  # Should be hashed


def test_authenticate_user_success(session):
    """Test authenticating an existing user with correct credentials"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    created_user = create_user(session, user_data)

    # Authenticate the user
    authenticated_user = authenticate_user(session, "test@example.com", "password123")

    assert authenticated_user is not None
    assert authenticated_user.id == created_user.id
    assert authenticated_user.email == "test@example.com"


def test_authenticate_user_failure_wrong_password(session):
    """Test authenticating with wrong password"""
    # Create a user first
    user_data = UserCreate(email="test@example.com", password="password123")
    create_user(session, user_data)

    # Try to authenticate with wrong password
    authenticated_user = authenticate_user(session, "test@example.com", "wrong_password")

    assert authenticated_user is None


def test_authenticate_user_failure_nonexistent_user(session):
    """Test authenticating a non-existent user"""
    authenticated_user = authenticate_user(session, "nonexistent@example.com", "password123")

    assert authenticated_user is None