from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from datetime import date

from app.models.appraisal_cycle import AppraisalCycle
from app.models.user import User
from app.repository.base import BaseRepository
from app.schemas.appraisal_cycle import AppraisalCycleCreate, AppraisalCycleUpdate, AppraisalCycle as AppraisalCycleSchema
from app.utils.constants import AppraisalCycleStatus


class AppraisalCycleService:
    """Appraisal cycle service."""
    
    def __init__(self):
        self.cycle_repo = BaseRepository(AppraisalCycle)

    def create_cycle(
        self, 
        db: Session, 
        cycle_in: AppraisalCycleCreate, 
        current_user: User
    ) -> AppraisalCycle:
        """Create a new appraisal cycle."""
        # Only admin and HR can create cycles
        if current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to create appraisal cycles"
            )
        
        # Validate dates
        if cycle_in.start_date >= cycle_in.end_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Start date must be before end date"
            )
        
        cycle_data = cycle_in.model_dump()
        return self.cycle_repo.create(db, cycle_data)

    def get_cycle(self, db: Session, cycle_id: int) -> AppraisalCycle:
        """Get an appraisal cycle by ID."""
        cycle = self.cycle_repo.get(db, cycle_id)
        if not cycle:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Appraisal cycle not found"
            )
        return cycle

    def get_cycles(
        self, 
        db: Session,
        skip: int = 0, 
        limit: int = 100,
        status: Optional[str] = None
    ) -> List[AppraisalCycle]:
        """Get appraisal cycles with optional filters."""
        if status:
            filters = {"status": status}
        else:
            filters = {}
        return self.cycle_repo.get_multi(db, skip=skip, limit=limit, filters=filters)

    def update_cycle(
        self, 
        db: Session, 
        cycle_id: int, 
        cycle_update: AppraisalCycleUpdate, 
        current_user: User
    ) -> AppraisalCycle:
        """Update an appraisal cycle."""
        # Only admin and HR can update cycles
        if current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update appraisal cycles"
            )
        
        cycle = self.get_cycle(db, cycle_id)
        
        # Validate dates if both are provided
        update_data = cycle_update.model_dump(exclude_unset=True)
        start_date = update_data.get("start_date", cycle.start_date)
        end_date = update_data.get("end_date", cycle.end_date)
        
        if start_date >= end_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Start date must be before end date"
            )
        
        return self.cycle_repo.update(db, cycle, update_data)

    def delete_cycle(self, db: Session, cycle_id: int, current_user: User) -> bool:
        """Delete an appraisal cycle."""
        # Only admin and HR can delete cycles
        if current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete appraisal cycles"
            )
        
        return self.cycle_repo.delete(db, cycle_id)

