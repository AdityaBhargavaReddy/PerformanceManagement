from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import get_current_active_user
from app.models.user import User
from app.schemas.appraisal_cycle import AppraisalCycle, AppraisalCycleCreate, AppraisalCycleUpdate
from app.services.appraisal_cycle_service import AppraisalCycleService

router = APIRouter(prefix="/appraisal-cycles", tags=["appraisal-cycles"])
cycle_service = AppraisalCycleService()


@router.post("", response_model=AppraisalCycle, status_code=status.HTTP_201_CREATED)
def create_appraisal_cycle(
    cycle_in: AppraisalCycleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new appraisal cycle."""
    return cycle_service.create_cycle(db, cycle_in, current_user)


@router.get("", response_model=List[AppraisalCycle])
def get_appraisal_cycles(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get appraisal cycles with optional filters."""
    return cycle_service.get_cycles(db, skip, limit, status)


@router.get("/{cycle_id}", response_model=AppraisalCycle)
def get_appraisal_cycle(
    cycle_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get an appraisal cycle by ID."""
    return cycle_service.get_cycle(db, cycle_id)


@router.put("/{cycle_id}", response_model=AppraisalCycle)
def update_appraisal_cycle(
    cycle_id: int,
    cycle_update: AppraisalCycleUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update an appraisal cycle."""
    return cycle_service.update_cycle(db, cycle_id, cycle_update, current_user)


@router.delete("/{cycle_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_appraisal_cycle(
    cycle_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete an appraisal cycle."""
    cycle_service.delete_cycle(db, cycle_id, current_user)
    return None

