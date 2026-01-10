"""Task Pydantic schemas for request/response validation."""
from datetime import date, datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TaskCreate(BaseModel):
    """Schema for task creation."""

    title: str = Field(max_length=200)
    description: Optional[str] = None
    priority: str = "low"
    tags: Optional[list[str]] = None

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, v: str) -> str:
        """Validate priority is valid enum."""
        if v not in ["low", "medium", "high"]:
            raise ValueError("Priority must be one of: low, medium, high")
        return v

    @field_validator("tags")
    @classmethod
    def validate_tags(cls, v: Optional[list[str]]) -> Optional[list[str]]:
        """Validate tags constraints."""
        if v is not None:
            if len(v) > 10:
                raise ValueError("Maximum 10 tags allowed")
            for tag in v:
                if len(tag) > 30:
                    raise ValueError("Each tag must be max 30 characters")
        return v


class TaskUpdate(BaseModel):
    """Schema for task updates (all fields optional)."""

    title: Optional[str] = Field(default=None, max_length=200)
    description: Optional[str] = None
    priority: Optional[str] = None
    tags: Optional[list[str]] = None

    @field_validator("priority")
    @classmethod
    def validate_priority(cls, v: Optional[str]) -> Optional[str]:
        """Validate priority if provided."""
        if v is not None and v not in ["low", "medium", "high"]:
            raise ValueError("Priority must be one of: low, medium, high")
        return v


class TaskResponse(BaseModel):
    """Schema for task response."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: Optional[str]
    completed: bool
    priority: str
    completion_date: Optional[date]
    tags: Optional[str]  # JSON string
    user_id: int
    created_at: datetime
    updated_at: datetime
