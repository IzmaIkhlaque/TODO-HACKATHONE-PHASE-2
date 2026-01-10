"""Task CRUD routes with strict user isolation."""
import json
from datetime import date, datetime

from fastapi import APIRouter, Depends
from sqlmodel import Session

from app.dependencies.auth import get_current_user
from app.dependencies.database import get_session
from app.models import Task
from app.schemas import TaskCreate, TaskResponse, TaskUpdate
from app.services import task_service

router = APIRouter(prefix="/api/tasks", tags=["tasks"])


@router.get("/", response_model=list[TaskResponse])
def get_tasks(
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Get all tasks for the authenticated user.

    Args:
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        List of TaskResponse objects for the user
    """
    tasks = task_service.get_user_tasks(current_user_id, session)
    return tasks


@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(
    task_data: TaskCreate,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Create a new task for the authenticated user.

    Args:
        task_data: Task creation data
        current_user_id: User ID from JWT token (NEVER from request body)
        session: Database session

    Returns:
        Created TaskResponse object
    """
    # Convert tags list to JSON string
    tags_json = None
    if task_data.tags:
        tags_json = json.dumps(task_data.tags)

    # Create task with user_id from JWT
    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        priority=task_data.priority,
        tags=tags_json,
        user_id=current_user_id,  # CRITICAL: Always from JWT, never from client
        completed=False,
        completion_date=None,
    )

    session.add(new_task)
    session.commit()
    session.refresh(new_task)

    return new_task


@router.get("/{task_id}", response_model=TaskResponse)
def get_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Get a single task by ID (ownership verified).

    Args:
        task_id: Task ID to retrieve
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        TaskResponse object

    Raises:
        HTTPException: 404 if not found, 403 if not owned by user
    """
    task = task_service.verify_task_ownership(task_id, current_user_id, session)
    return task


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Update a task (ownership verified).

    Args:
        task_id: Task ID to update
        task_data: Task update data (all fields optional)
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        Updated TaskResponse object

    Raises:
        HTTPException: 404 if not found, 403 if not owned by user
    """
    task = task_service.verify_task_ownership(task_id, current_user_id, session)

    # Update only provided fields
    update_data = task_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if field == "tags" and value is not None:
            # Convert tags list to JSON string
            value = json.dumps(value)
        setattr(task, field, value)

    # Auto-update timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


@router.delete("/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Delete a task (ownership verified).

    Args:
        task_id: Task ID to delete
        current_user_id: User ID from JWT token
        session: Database session

    Raises:
        HTTPException: 404 if not found, 403 if not owned by user
    """
    task = task_service.verify_task_ownership(task_id, current_user_id, session)

    session.delete(task)
    session.commit()

    return None


@router.patch("/{task_id}/complete", response_model=TaskResponse)
def toggle_task_completion(
    task_id: int,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Toggle task completion status and set/clear completion_date.

    Args:
        task_id: Task ID to toggle
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        Updated TaskResponse object

    Raises:
        HTTPException: 404 if not found, 403 if not owned by user
    """
    task = task_service.verify_task_ownership(task_id, current_user_id, session)

    # Toggle completion
    task.completed = not task.completed

    # Set or clear completion date
    if task.completed:
        task.completion_date = date.today()
    else:
        task.completion_date = None

    # Update timestamp
    task.updated_at = datetime.utcnow()

    session.add(task)
    session.commit()
    session.refresh(task)

    return task
