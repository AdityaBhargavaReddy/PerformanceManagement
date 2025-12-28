from pydantic import BaseModel
from typing import Optional
from datetime import datetime, date


class GoalBase(BaseModel):
    """Base goal schema."""
    title: str
    description: Optional[str] = None
    goal_type: str = "performance"
    target_value: Optional[float] = None
    current_value: Optional[float] = 0.0
    unit: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    progress_notes: Optional[str] = None


class GoalCreate(GoalBase):
    """Goal creation schema."""
    user_id: int
    manager_id: Optional[int] = None
    status: str = "draft"


class GoalUpdate(BaseModel):
    """Goal update schema."""
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None
    goal_type: Optional[str] = None
    target_value: Optional[float] = None
    current_value: Optional[float] = None
    unit: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    progress_notes: Optional[str] = None


class GoalInDB(GoalBase):
    """Goal in database schema."""
    id: int
    user_id: int
    manager_id: Optional[int] = None
    status: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class Goal(GoalInDB):
    """Goal response schema."""
    pass

