from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlmodel import Session
from ..config import settings

# Create the database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,  # Set to True for SQL query logging
    pool_pre_ping=True,  # Verify connections before use
    pool_recycle=300,  # Recycle connections every 5 minutes
)

# Create a configured "SessionLocal" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_session():
    """
    Dependency to get a database session for each request
    """
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()

def get_session_direct() -> Session:
    """
    Direct function to get a database session (useful for non-request contexts)
    """
    return SessionLocal()