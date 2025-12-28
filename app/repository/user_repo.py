from typing import Optional, List
from sqlalchemy.orm import Session

from app.models.user import User
from app.repository.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """User repository."""
    
    def __init__(self):
        super().__init__(User)

    def get_by_email(self, db: Session, email: str) -> Optional[User]:
        """Get user by email."""
        return db.query(User).filter(User.email == email).first()

    def get_by_employee_id(self, db: Session, employee_id: str) -> Optional[User]:
        """Get user by employee ID."""
        return db.query(User).filter(User.employee_id == employee_id).first()

    def get_direct_reports(self, db: Session, manager_id: int) -> List[User]:
        """Get all direct reports of a manager."""
        return db.query(User).filter(User.manager_id == manager_id).all()

    def get_by_role(self, db: Session, role: str, skip: int = 0, limit: int = 100) -> List[User]:
        """Get users by role."""
        return db.query(User).filter(User.role == role).offset(skip).limit(limit).all()


# Convenience function
def get_user_by_email(db: Session, email: str) -> Optional[User]:
    """Get user by email."""
    repo = UserRepository()
    return repo.get_by_email(db, email)

