from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date


class AppraisalCycleBase(BaseModel):
    """Base appraisal cycle schema."""
    name: str
    description: Optional[str] = None
    start_date: date
    end_date: date
    self_review_deadline: Optional[date] = None
    manager_review_deadline: Optional[date] = None
    hr_review_deadline: Optional[date] = None


class AppraisalCycleCreate(AppraisalCycleBase):
    """Appraisal cycle creation schema."""
    status: str = "draft"


class AppraisalCycleUpdate(BaseModel):
    """Appraisal cycle update schema."""
    name: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    self_review_deadline: Optional[date] = None
    manager_review_deadline: Optional[date] = None
    hr_review_deadline: Optional[date] = None


class AppraisalCycleInDB(AppraisalCycleBase):
    """Appraisal cycle in database schema."""
    id: int
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class AppraisalCycle(AppraisalCycleInDB):
    """Appraisal cycle response schema."""
    pass

