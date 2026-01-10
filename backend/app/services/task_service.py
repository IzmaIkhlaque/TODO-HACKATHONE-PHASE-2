"""Task service with user isolation helpers."""
from fastapi import HTTPException
from sqlmodel import Session, select

from app.models import Task


def get_user_tasks(user_id: int, session: Session) -> list[Task]:
    """
    Get all tasks for a specific user.

    Args:
        user_id: User ID to filter tasks
        session: Database session

    Returns:
        List of tasks owned by the user, ordered by creation date descending
    """
    statement = (
        select(Task)
        .where(Task.user_id == user_id)
        .order_by(Task.created_at.desc())
    )
    tasks = session.exec(statement).all()
    return list(tasks)


def verify_task_ownership(task_id: int, user_id: int, session: Session) -> Task:
    """
    Verify that a task belongs to the specified user.

    Args:
        task_id: Task ID to verify
        user_id: User ID to check ownership
        session: Database session

    Returns:
        Task object if ownership is valid

    Raises:
        HTTPException: 404 if task not found, 403 if user doesn't own task
    """
    task = session.get(Task, task_id)

    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    if task.user_id != user_id:
        raise HTTPException(status_code=403, detail="You do not own this task")

    return task
