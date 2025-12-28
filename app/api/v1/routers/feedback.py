from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import get_current_active_user
from app.models.user import User
from app.schemas.feedback import Feedback, FeedbackCreate, FeedbackUpdate
from app.services.feedback_service import FeedbackService

router = APIRouter(prefix="/feedbacks", tags=["feedbacks"])
feedback_service = FeedbackService()


@router.post("", response_model=Feedback, status_code=status.HTTP_201_CREATED)
def create_feedback(
    feedback_in: FeedbackCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new feedback."""
    return feedback_service.create_feedback(db, feedback_in, current_user)


@router.get("", response_model=List[Feedback])
def get_feedbacks(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    from_user_id: Optional[int] = Query(None),
    to_user_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    feedback_type: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get feedbacks with optional filters."""
    return feedback_service.get_feedbacks(
        db, current_user, skip, limit, from_user_id, to_user_id, status, feedback_type
    )


@router.get("/{feedback_id}", response_model=Feedback)
def get_feedback(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a feedback by ID."""
    return feedback_service.get_feedback(db, feedback_id, current_user)


@router.put("/{feedback_id}", response_model=Feedback)
def update_feedback(
    feedback_id: int,
    feedback_update: FeedbackUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a feedback."""
    return feedback_service.update_feedback(db, feedback_id, feedback_update, current_user)


@router.delete("/{feedback_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_feedback(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a feedback."""
    feedback_service.delete_feedback(db, feedback_id, current_user)
    return None


@router.post("/{feedback_id}/submit", response_model=Feedback)
def submit_feedback(
    feedback_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Submit a feedback (change status from draft to submitted)."""
    return feedback_service.submit_feedback(db, feedback_id, current_user)

