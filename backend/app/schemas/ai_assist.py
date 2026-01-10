"""AI Task Assistant request and response schemas."""
from pydantic import BaseModel, Field


class AIAssistRequest(BaseModel):
    """Request schema for AI task parsing."""

    message: str = Field(
        ...,
        min_length=1,
        max_length=500,
        description="Natural language message describing the task",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "message": "Remind me to buy groceries tomorrow, it's high priority"
            }
        }


class AIAssistResponse(BaseModel):
    """Response schema for AI task parsing."""

    task_id: int
    title: str
    description: str | None = None
    priority: str
    tags: list[str] | None = None
    ai_interpretation: str = Field(
        description="Explanation of how the AI interpreted the message"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "task_id": 1,
                "title": "Buy groceries",
                "description": "Purchase groceries for the week",
                "priority": "high",
                "tags": ["shopping", "errands"],
                "ai_interpretation": "Created a high-priority shopping task for tomorrow",
            }
        }
