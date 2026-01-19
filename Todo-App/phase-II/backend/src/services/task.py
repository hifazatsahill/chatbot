from sqlmodel import Session, select
from typing import List, Optional
from ..models.task import Task, TaskCreate, TaskUpdate
from ..models.user import User


def get_tasks_by_user_id(session: Session, user_id: str) -> List[Task]:
    """Get all tasks for a specific user"""
    statement = select(Task).where(Task.user_id == user_id)
    return session.exec(statement).all()


def get_task_by_id(session: Session, task_id: str, user_id: str) -> Optional[Task]:
    """Get a specific task by ID for a specific user"""
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    return session.exec(statement).first()


def create_task_for_user(session: Session, task_create: TaskCreate, user_id: str) -> Task:
    """Create a new task for a specific user"""
    task_data = task_create.model_dump()
    task_data['user_id'] = user_id
    db_task = Task(**task_data)
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def update_task(session: Session, task_id: str, task_update: TaskUpdate, user_id: str) -> Optional[Task]:
    """Update a specific task for a specific user"""
    db_task = get_task_by_id(session, task_id, user_id)
    if not db_task:
        return None

    # Update only provided fields
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


def delete_task(session: Session, task_id: str, user_id: str) -> bool:
    """Delete a specific task for a specific user"""
    db_task = get_task_by_id(session, task_id, user_id)
    if not db_task:
        return False

    session.delete(db_task)
    session.commit()
    return True


def toggle_task_completion(session: Session, task_id: str, user_id: str, completed: bool) -> Optional[Task]:
    """Toggle completion status of a task for a specific user"""
    db_task = get_task_by_id(session, task_id, user_id)
    if not db_task:
        return None

    db_task.completed = completed
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task