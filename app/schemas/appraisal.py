from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime, date


class AppraisalBase(BaseModel):
    """Base appraisal schema."""
    cycle_id: int
    user_id: int
    reviewer_id: Optional[int] = None
    self_review_comments: Optional[str] = None
    self_review_rating: Optional[float] = None
    manager_review_comments: Optional[str] = None
    manager_review_rating: Optional[float] = None
    hr_review_comments: Optional[str] = None
    hr_review_rating: Optional[float] = None
    final_rating: Optional[float] = None
    final_comments: Optional[str] = None
    additional_data: Optional[Dict[str, Any]] = None


class AppraisalCreate(AppraisalBase):
    """Appraisal creation schema."""
    status: str = "draft"


class AppraisalUpdate(BaseModel):
    """Appraisal update schema."""
    status: Optional[str] = None
    reviewer_id: Optional[int] = None
    self_review_comments: Optional[str] = None
    self_review_rating: Optional[float] = None
    manager_review_comments: Optional[str] = None
    manager_review_rating: Optional[float] = None
    hr_review_comments: Optional[str] = None
    hr_review_rating: Optional[float] = None
    final_rating: Optional[float] = None
    final_comments: Optional[str] = None
    additional_data: Optional[Dict[str, Any]] = None


class AppraisalInDB(AppraisalBase):
    """Appraisal in database schema."""
    id: int
    status: str
    self_review_submitted_at: Optional[date] = None
    manager_review_submitted_at: Optional[date] = None
    hr_review_submitted_at: Optional[date] = None
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class Appraisal(AppraisalInDB):
    """Appraisal response schema."""
    pass

