"""AI Task Assistant endpoint for natural language task creation."""
import json
import logging

from fastapi import APIRouter, Depends, HTTPException, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlmodel import Session

from app.dependencies.auth import get_current_user
from app.dependencies.database import get_session
from app.models import Task
from app.schemas import AIAssistRequest, AIAssistResponse
from app.services import ai_service

# Configure rate limiter
limiter = Limiter(key_func=get_remote_address)

router = APIRouter(prefix="/api/ai-assist", tags=["ai-assistant"])

# Configure logging
logger = logging.getLogger(__name__)


@router.post("/", response_model=AIAssistResponse)
@limiter.limit("10/minute")
async def create_task_from_message(
    request: Request,
    ai_request: AIAssistRequest,
    current_user_id: int = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Create a task from natural language message using AI parsing.

    This endpoint uses OpenAI to parse a natural language message into structured
    task fields (title, description, priority, tags), then creates the task.

    Rate limit: 10 requests per minute per IP address.

    Args:
        request: FastAPI request (for rate limiting)
        ai_request: Natural language message from user
        current_user_id: User ID from JWT token
        session: Database session

    Returns:
        AIAssistResponse with created task details and AI interpretation

    Raises:
        HTTPException: 400 if AI parsing fails, 429 if rate limit exceeded, 500 for server errors
    """
    try:
        logger.info(
            f"AI assist request from user {current_user_id}: {ai_request.message[:100]}"
        )

        # Parse message with AI
        try:
            parsed = ai_service.parse_task_message(ai_request.message)
        except Exception as e:
            logger.error(f"AI parsing failed: {e}")
            raise HTTPException(
                status_code=400,
                detail=str(e),
            )

        # Convert tags list to JSON string for storage
        tags_json = None
        if parsed["tags"]:
            tags_json = json.dumps(parsed["tags"])

        # Create task with parsed fields
        new_task = Task(
            title=parsed["title"],
            description=parsed["description"],
            priority=parsed["priority"],
            tags=tags_json,
            user_id=current_user_id,  # CRITICAL: Always from JWT, never from client
            completed=False,
            completion_date=None,
        )

        session.add(new_task)
        session.commit()
        session.refresh(new_task)

        logger.info(
            f"Created task {new_task.id} from AI parsing for user {current_user_id}"
        )

        # Return response with AI interpretation
        return AIAssistResponse(
            task_id=new_task.id,
            title=new_task.title,
            description=new_task.description,
            priority=new_task.priority,
            tags=parsed["tags"],
            ai_interpretation=parsed["interpretation"],
        )

    except HTTPException:
        # Re-raise HTTP exceptions (400, 429, etc.)
        raise
    except Exception as e:
        logger.error(f"Unexpected error in AI assist endpoint: {e}")
        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred. Please try again or create the task manually.",
        )
