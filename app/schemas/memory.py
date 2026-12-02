from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class MemoryCreate(BaseModel):
    title: str
    content: str
    category: Optional[str] = "general"


class MemoryUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    category: Optional[str] = None


class MemoryOut(BaseModel):
    id: int
    title: str
    content: str
    category: Optional[str]
    workspace_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True