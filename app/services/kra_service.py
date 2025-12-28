from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.kra import KRA
from app.models.user import User
from app.repository.kra_repo import KRARepository
from app.schemas.kra import KRACreate, KRAUpdate, KRA as KRASchema
from app.utils.constants import KRAStatus


class KRAService:
    """KRA service."""
    
    def __init__(self):
        self.kra_repo = KRARepository()

    def create_kra(self, db: Session, kra_in: KRACreate, current_user: User) -> KRA:
        """Create a new KRA."""
        # Check permissions - users can only create KRAs for themselves unless they're admin/hr
        if kra_in.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to create KRAs for other users"
            )
        
        kra_data = kra_in.model_dump()
        return self.kra_repo.create(db, kra_data)

    def get_kra(self, db: Session, kra_id: int, current_user: User) -> KRA:
        """Get a KRA by ID."""
        kra = self.kra_repo.get(db, kra_id)
        if not kra:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="KRA not found"
            )
        
        # Check permissions
        if kra.user_id != current_user.id and current_user.role not in ["admin", "hr", "manager"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view this KRA"
            )
        
        return kra

    def get_kras(
        self, 
        db: Session, 
        current_user: User,
        skip: int = 0, 
        limit: int = 100,
        user_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[KRA]:
        """Get KRAs with optional filters."""
        # Regular users can only see their own KRAs
        if current_user.role == "employee":
            user_id = current_user.id
        
        if user_id:
            if status:
                return self.kra_repo.get_by_user_and_status(db, user_id, status, skip, limit)
            return self.kra_repo.get_by_user(db, user_id, skip, limit)
        
        if status:
            return self.kra_repo.get_by_status(db, status, skip, limit)
        
        filters = {}
        return self.kra_repo.get_multi(db, skip=skip, limit=limit, filters=filters)

    def update_kra(
        self, 
        db: Session, 
        kra_id: int, 
        kra_update: KRAUpdate, 
        current_user: User
    ) -> KRA:
        """Update a KRA."""
        kra = self.get_kra(db, kra_id, current_user)
        
        # Check permissions - users can only update their own KRAs unless they're admin/hr
        if kra.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this KRA"
            )
        
        update_data = kra_update.model_dump(exclude_unset=True)
        return self.kra_repo.update(db, kra, update_data)

    def delete_kra(self, db: Session, kra_id: int, current_user: User) -> bool:
        """Delete a KRA."""
        kra = self.get_kra(db, kra_id, current_user)
        
        # Check permissions
        if kra.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this KRA"
            )
        
        return self.kra_repo.delete(db, kra_id)

