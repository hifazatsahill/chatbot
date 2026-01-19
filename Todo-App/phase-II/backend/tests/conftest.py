"""Configuration for pytest."""
import pytest
from sqlmodel import create_engine, Session
from backend.src.core.database import engine


@pytest.fixture(scope="session")
def db_engine():
    """Create a test database engine."""
    engine = create_engine("sqlite:///:memory:")
    yield engine


@pytest.fixture(scope="function")
def db_session(db_engine):
    """Create a test database session."""
    with Session(db_engine) as session:
        yield session