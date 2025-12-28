from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date

from app.models.appraisal import Appraisal
from app.models.user import User
from app.repository.appraisal_repo import AppraisalRepository
from app.schemas.appraisal import AppraisalCreate, AppraisalUpdate, Appraisal as AppraisalSchema
from app.utils.constants import AppraisalStatus


class AppraisalService:
    """Appraisal service."""
    
    def __init__(self):
        self.appraisal_repo = AppraisalRepository()

    def create_appraisal(
        self, 
        db: Session, 
        appraisal_in: AppraisalCreate, 
        current_user: User
    ) -> Appraisal:
        """Create a new appraisal."""
        # Only admin and HR can create appraisals
        if current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to create appraisals"
            )
        
        # Check if appraisal already exists for user and cycle
        existing = self.appraisal_repo.get_by_user_and_cycle(
            db, appraisal_in.user_id, appraisal_in.cycle_id
        )
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Appraisal already exists for this user and cycle"
            )
        
        appraisal_data = appraisal_in.model_dump()
        return self.appraisal_repo.create(db, appraisal_data)

    def get_appraisal(self, db: Session, appraisal_id: int, current_user: User) -> Appraisal:
        """Get an appraisal by ID."""
        appraisal = self.appraisal_repo.get(db, appraisal_id)
        if not appraisal:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Appraisal not found"
            )
        
        # Check permissions - user can see their own appraisals, managers can see their reports
        if (appraisal.user_id != current_user.id and 
            current_user.role not in ["admin", "hr"] and
            appraisal.reviewer_id != current_user.id):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view this appraisal"
            )
        
        return appraisal

    def get_appraisals(
        self, 
        db: Session, 
        current_user: User,
        skip: int = 0, 
        limit: int = 100,
        user_id: Optional[int] = None,
        cycle_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[Appraisal]:
        """Get appraisals with optional filters."""
        # Regular users can only see their own appraisals
        if current_user.role == "employee":
            user_id = current_user.id
        
        # Managers can see appraisals they're reviewing
        if current_user.role == "manager" and not user_id:
            return self.appraisal_repo.get_by_reviewer(db, current_user.id, skip, limit)
        
        if user_id:
            user_appraisals = self.appraisal_repo.get_by_user(db, user_id, skip, limit)
            if status:
                return [a for a in user_appraisals if a.status == status]
            return user_appraisals
        
        if cycle_id:
            return self.appraisal_repo.get_by_cycle(db, cycle_id, skip, limit)
        
        if status:
            return self.appraisal_repo.get_by_status(db, status, skip, limit)
        
        filters = {}
        return self.appraisal_repo.get_multi(db, skip=skip, limit=limit, filters=filters)

    def update_appraisal(
        self, 
        db: Session, 
        appraisal_id: int, 
        appraisal_update: AppraisalUpdate, 
        current_user: User
    ) -> Appraisal:
        """Update an appraisal."""
        appraisal = self.get_appraisal(db, appraisal_id, current_user)
        
        update_data = appraisal_update.model_dump(exclude_unset=True)
        
        # Status-based permission checks
        if appraisal.status == "self_review":
            if current_user.id != appraisal.user_id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only the employee can submit self review"
                )
            if "self_review_comments" in update_data or "self_review_rating" in update_data:
                update_data["self_review_submitted_at"] = date.today()
                update_data["status"] = "manager_review"
        
        elif appraisal.status == "manager_review":
            if current_user.role not in ["admin", "hr", "manager"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only managers can submit manager review"
                )
            if "manager_review_comments" in update_data or "manager_review_rating" in update_data:
                update_data["manager_review_submitted_at"] = date.today()
                update_data["status"] = "hr_review"
        
        elif appraisal.status == "hr_review":
            if current_user.role not in ["admin", "hr"]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Only HR can submit HR review"
                )
            if "hr_review_comments" in update_data or "hr_review_rating" in update_data:
                update_data["hr_review_submitted_at"] = date.today()
                update_data["status"] = "completed"
        
        return self.appraisal_repo.update(db, appraisal, update_data)

    def delete_appraisal(self, db: Session, appraisal_id: int, current_user: User) -> bool:
        """Delete an appraisal."""
        # Only admin and HR can delete appraisals
        if current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete appraisals"
            )
        
        return self.appraisal_repo.delete(db, appraisal_id)

