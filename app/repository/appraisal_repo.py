from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.appraisal import Appraisal
from app.repository.base import BaseRepository


class AppraisalRepository(BaseRepository[Appraisal]):
    """Appraisal repository."""
    
    def __init__(self):
        super().__init__(Appraisal)

    def get_by_user(self, db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Appraisal]:
        """Get all appraisals for a user."""
        return db.query(Appraisal).filter(Appraisal.user_id == user_id).offset(skip).limit(limit).all()

    def get_by_cycle(self, db: Session, cycle_id: int, skip: int = 0, limit: int = 100) -> List[Appraisal]:
        """Get all appraisals in a cycle."""
        return db.query(Appraisal).filter(Appraisal.cycle_id == cycle_id).offset(skip).limit(limit).all()

    def get_by_reviewer(self, db: Session, reviewer_id: int, skip: int = 0, limit: int = 100) -> List[Appraisal]:
        """Get all appraisals reviewed by a reviewer."""
        return db.query(Appraisal).filter(Appraisal.reviewer_id == reviewer_id).offset(skip).limit(limit).all()

    def get_by_status(self, db: Session, status: str, skip: int = 0, limit: int = 100) -> List[Appraisal]:
        """Get appraisals by status."""
        return db.query(Appraisal).filter(Appraisal.status == status).offset(skip).limit(limit).all()

    def get_by_user_and_cycle(
        self, 
        db: Session, 
        user_id: int, 
        cycle_id: int
    ) -> Optional[Appraisal]:
        """Get appraisal by user and cycle."""
        return (
            db.query(Appraisal)
            .filter(Appraisal.user_id == user_id, Appraisal.cycle_id == cycle_id)
            .first()
        )

