from pydantic import BaseModel, Field
from typing import Literal, Optional

Priority = Literal["LOW", "MEDIUM", "HIGH"]


class TodoCreateRequest(BaseModel):
    title: str = Field(..., examples=["장보기"])
    priority: Priority = "MEDIUM"
    due_date: Optional[str] = Field(default=None, examples=["2026-08-13"])


class TodoResponse(BaseModel):
    todo_id: str
    title: str
    priority: Priority
    due_date: Optional[str] = None
    done: bool
    created_at: str


class TodoUpdateRequest(BaseModel):
    done: bool
