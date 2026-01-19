from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select, and_
from typing import List
from ..database.session import get_session
from ..models.task import Task, TaskCreate, TaskUpdate, TaskPartialUpdate
from ..models.user import User
from ..schemas.task import TaskRead
from ..auth.middleware import verify_jwt_token, validate_user_id_match
from ..utils.exceptions import TaskNotFoundException, UnauthorizedAccessException
from ..auth.utils import decode_token_for_user_id

router = APIRouter()

@router.get("/users/{user_id}/tasks", response_model=List[TaskRead])
def get_tasks(
    user_id: str,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Get all tasks for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Query tasks for the authenticated user
    tasks = session.exec(
        select(Task).where(Task.user_id == user_id)
    ).all()

    return tasks

@router.post("/users/{user_id}/tasks", response_model=TaskRead)
def create_task(
    user_id: str,
    task: TaskCreate,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Create a new task for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Verify that the user_id in the task matches the authenticated user
    if task.user_id != user_id:
        raise UnauthorizedAccessException()

    # Verify that the user exists
    user = session.get(User, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Create the task
    db_task = Task(**task.model_dump())
    session.add(db_task)
    session.commit()
    session.refresh(db_task)

    return db_task

@router.get("/users/{user_id}/tasks/{task_id}", response_model=TaskRead)
def get_task(
    user_id: str,
    task_id: str,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Query the specific task for the authenticated user
    task = session.exec(
        select(Task).where(
            and_(Task.id == task_id, Task.user_id == user_id)
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    return task

@router.put("/users/{user_id}/tasks/{task_id}", response_model=TaskRead)
def update_task(
    user_id: str,
    task_id: str,
    task_update: TaskUpdate,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Update a specific task by ID for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Query the specific task for the authenticated user
    task = session.exec(
        select(Task).where(
            and_(Task.id == task_id, Task.user_id == user_id)
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    # Update task fields if they are provided
    update_data = task_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    session.add(task)
    session.commit()
    session.refresh(task)

    return task

@router.delete("/users/{user_id}/tasks/{task_id}")
def delete_task(
    user_id: str,
    task_id: str,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task by ID for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Query the specific task for the authenticated user
    task = session.exec(
        select(Task).where(
            and_(Task.id == task_id, Task.user_id == user_id)
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    session.delete(task)
    session.commit()

    return {"message": "Task deleted successfully"}

@router.patch("/users/{user_id}/tasks/{task_id}/complete", response_model=TaskRead)
def update_task_completion(
    user_id: str,
    task_id: str,
    task_update: TaskPartialUpdate,
    token_data = Depends(verify_jwt_token),
    session: Session = Depends(get_session)
):
    """
    Update the completion status of a specific task by ID for a specific user
    """
    # Validate that the user_id in the URL matches the user_id in the token
    validate_user_id_match(user_id, token_data.user_id)

    # Query the specific task for the authenticated user
    task = session.exec(
        select(Task).where(
            and_(Task.id == task_id, Task.user_id == user_id)
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    # Update only the completed field
    if task_update.completed is not None:
        task.completed = task_update.completed

    session.add(task)
    session.commit()
    session.refresh(task)

    return task