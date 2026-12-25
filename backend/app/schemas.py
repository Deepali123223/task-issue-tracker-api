from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class IssueCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    status: Optional[str] = "open"


class IssueUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


class IssueResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    status: str
    created_at: Optional[datetime] = None