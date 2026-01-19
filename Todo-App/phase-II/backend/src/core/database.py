from sqlmodel import create_engine, Session
from sqlalchemy.orm import sessionmaker
import os
from typing import Generator


# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app.db")

# Create engine
engine = create_engine(DATABASE_URL, echo=False)


def get_session() -> Generator[Session, None, None]:
    """Dependency to get database session"""
    with Session(engine) as session:
        yield session


# Create session maker for direct access if needed
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def create_db_and_tables():
    """Create database tables"""
    from ..models import User, Task
    from sqlmodel import SQLModel

    SQLModel.metadata.create_all(bind=engine)