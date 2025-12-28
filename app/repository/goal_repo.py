from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.goal import Goal
from app.repository.base import BaseRepository


class GoalRepository(BaseRepository[Goal]):
    """Goal repository."""
    
    def __init__(self):
        super().__init__(Goal)

    def get_by_user(self, db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Goal]:
        """Get all goals for a user."""
        return db.query(Goal).filter(Goal.user_id == user_id).offset(skip).limit(limit).all()

    def get_by_manager(self, db: Session, manager_id: int, skip: int = 0, limit: int = 100) -> List[Goal]:
        """Get all goals managed by a manager."""
        return db.query(Goal).filter(Goal.manager_id == manager_id).offset(skip).limit(limit).all()

    def get_by_status(self, db: Session, status: str, skip: int = 0, limit: int = 100) -> List[Goal]:
        """Get goals by status."""
        return db.query(Goal).filter(Goal.status == status).offset(skip).limit(limit).all()

    def get_by_user_and_status(
        self, 
        db: Session, 
        user_id: int, 
        status: str,
        skip: int = 0, 
        limit: int = 100
    ) -> List[Goal]:
        """Get goals by user and status."""
        return (
            db.query(Goal)
            .filter(Goal.user_id == user_id, Goal.status == status)
            .offset(skip)
            .limit(limit)
            .all()
        )

