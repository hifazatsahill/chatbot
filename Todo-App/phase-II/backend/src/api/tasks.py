from fastapi import APIRouter, Depends, HTTPException, Path
from sqlmodel import Session
from typing import List
from ..models.task import Task, TaskCreate, TaskRead, TaskUpdate
from ..models.user import User
from ..services.task import (
    get_tasks_by_user_id,
    get_task_by_id,
    create_task_for_user,
    update_task,
    delete_task,
    toggle_task_completion
)
from ..core.database import get_session
from ..auth.middleware import get_current_user, verify_user_id_match

router = APIRouter(prefix="/api/{user_id}", tags=["tasks"])


@router.get("/tasks", response_model=List[TaskRead])
def get_tasks(
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get all tasks for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    tasks = get_tasks_by_user_id(session, user_id)
    return tasks


@router.post("/tasks", response_model=TaskRead)
def create_task(
    task_create: TaskCreate,
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Create a new task for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    task = create_task_for_user(session, task_create, user_id)
    return task


@router.get("/tasks/{id}", response_model=TaskRead)
def get_task(
    id: str = Path(...),
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Get a specific task by ID for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    task = get_task_by_id(session, id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    return task


@router.put("/tasks/{id}", response_model=TaskRead)
def update_task_endpoint(
    id: str = Path(...),
    task_update: TaskUpdate = None,
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Update a specific task for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    updated_task = update_task(session, id, task_update, user_id)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated_task


@router.delete("/tasks/{id}")
def delete_task_endpoint(
    id: str = Path(...),
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Delete a specific task for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    success = delete_task(session, id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"success": True, "message": "Task deleted successfully"}


from pydantic import BaseModel

class TaskCompletionUpdate(BaseModel):
    completed: bool

@router.patch("/tasks/{id}/complete", response_model=TaskRead)
def toggle_task_completion_endpoint(
    id: str = Path(...),
    task_completion: TaskCompletionUpdate = None,
    user_id: str = Path(...),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session)
):
    """Toggle completion status of a task for the current user"""
    # Verify that the user_id in the path matches the current user's ID
    if not verify_user_id_match(current_user.id, user_id):
        raise HTTPException(status_code=403, detail="Access forbidden: user ID mismatch")

    updated_task = toggle_task_completion(session, id, user_id, task_completion.completed)
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")

    return updated_task