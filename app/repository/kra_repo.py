from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.kra import KRA
from app.repository.base import BaseRepository


class KRARepository(BaseRepository[KRA]):
    """KRA repository."""
    
    def __init__(self):
        super().__init__(KRA)

    def get_by_user(self, db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[KRA]:
        """Get all KRAs for a user."""
        return db.query(KRA).filter(KRA.user_id == user_id).offset(skip).limit(limit).all()

    def get_by_status(self, db: Session, status: str, skip: int = 0, limit: int = 100) -> List[KRA]:
        """Get KRAs by status."""
        return db.query(KRA).filter(KRA.status == status).offset(skip).limit(limit).all()

    def get_by_user_and_status(
        self, 
        db: Session, 
        user_id: int, 
        status: str,
        skip: int = 0, 
        limit: int = 100
    ) -> List[KRA]:
        """Get KRAs by user and status."""
        return (
            db.query(KRA)
            .filter(KRA.user_id == user_id, KRA.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )

