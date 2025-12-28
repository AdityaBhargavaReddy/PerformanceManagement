from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class FeedbackBase(BaseModel):
    """Base feedback schema."""
    title: str
    content: str
    feedback_type: str = "peer"  # peer, upward, downward, 360
    rating: Optional[float] = None
    is_anonymous: bool = False
    goal_id: Optional[int] = None
    kra_id: Optional[int] = None
    appraisal_id: Optional[int] = None


class FeedbackCreate(FeedbackBase):
    """Feedback creation schema."""
    to_user_id: int
    status: str = "draft"


class FeedbackUpdate(BaseModel):
    """Feedback update schema."""
    title: Optional[str] = None
    content: Optional[str] = None
    status: Optional[str] = None
    feedback_type: Optional[str] = None
    rating: Optional[float] = None
    is_anonymous: Optional[bool] = None
    goal_id: Optional[int] = None
    kra_id: Optional[int] = None
    appraisal_id: Optional[int] = None


class FeedbackInDB(FeedbackBase):
    """Feedback in database schema."""
    id: int
    from_user_id: int
    to_user_id: int
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class Feedback(FeedbackInDB):
    """Feedback response schema."""
    pass

