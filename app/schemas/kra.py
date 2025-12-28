from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class KRABase(BaseModel):
    """Base KRA schema."""
    title: str
    description: Optional[str] = None
    weight: float = 0.0
    target_score: Optional[float] = None
    achieved_score: Optional[float] = 0.0
    review_notes: Optional[str] = None


class KRACreate(KRABase):
    """KRA creation schema."""
    user_id: int
    status: str = "draft"


class KRAUpdate(BaseModel):
    """KRA update schema."""
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    weight: Optional[float] = None
    target_score: Optional[float] = None
    achieved_score: Optional[float] = None
    review_notes: Optional[str] = None


class KRAInDB(KRABase):
    """KRA in database schema."""
    id: int
    user_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class KRA(KRAInDB):
    """KRA response schema."""
    pass

