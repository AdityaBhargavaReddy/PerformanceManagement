from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.feedback import Feedback
from app.repository.base import BaseRepository


class FeedbackRepository(BaseRepository[Feedback]):
    """Feedback repository."""
    
    def __init__(self):
        super().__init__(Feedback)

    def get_by_from_user(self, db: Session, from_user_id: int, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get all feedbacks sent by a user."""
        return db.query(Feedback).filter(Feedback.from_user_id == from_user_id).offset(skip).limit(limit).all()

    def get_by_to_user(self, db: Session, to_user_id: int, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get all feedbacks received by a user."""
        return db.query(Feedback).filter(Feedback.to_user_id == to_user_id).offset(skip).limit(limit).all()

    def get_by_status(self, db: Session, status: str, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get feedbacks by status."""
        return db.query(Feedback).filter(Feedback.status == status).offset(skip).limit(limit).all()

    def get_by_type(self, db: Session, feedback_type: str, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get feedbacks by type."""
        return db.query(Feedback).filter(Feedback.feedback_type == feedback_type).offset(skip).limit(limit).all()

    def get_by_user_pair(
        self, 
        db: Session, 
        from_user_id: int, 
        to_user_id: int,
        skip: int = 0, 
        limit: int = 100
    ) -> List[Feedback]:
        """Get feedbacks between two users."""
        return (
            db.query(Feedback)
            .filter(Feedback.from_user_id == from_user_id, Feedback.to_user_id == to_user_id)
            .offset(skip)
            .limit(limit)
            .all()
        )

    def get_by_goal(self, db: Session, goal_id: int, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get feedbacks related to a goal."""
        return db.query(Feedback).filter(Feedback.goal_id == goal_id).offset(skip).limit(limit).all()

    def get_by_appraisal(self, db: Session, appraisal_id: int, skip: int = 0, limit: int = 100) -> List[Feedback]:
        """Get feedbacks related to an appraisal."""
        return db.query(Feedback).filter(Feedback.appraisal_id == appraisal_id).offset(skip).limit(limit).all()

