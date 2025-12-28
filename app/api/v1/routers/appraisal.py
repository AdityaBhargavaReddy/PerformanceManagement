from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import get_current_active_user
from app.models.user import User
from app.schemas.appraisal import Appraisal, AppraisalCreate, AppraisalUpdate
from app.services.appraisal_service import AppraisalService

router = APIRouter(prefix="/appraisals", tags=["appraisals"])
appraisal_service = AppraisalService()


@router.post("", response_model=Appraisal, status_code=status.HTTP_201_CREATED)
def create_appraisal(
    appraisal_in: AppraisalCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new appraisal."""
    return appraisal_service.create_appraisal(db, appraisal_in, current_user)


@router.get("", response_model=List[Appraisal])
def get_appraisals(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    user_id: Optional[int] = Query(None),
    cycle_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get appraisals with optional filters."""
    return appraisal_service.get_appraisals(db, current_user, skip, limit, user_id, cycle_id, status)


@router.get("/{appraisal_id}", response_model=Appraisal)
def get_appraisal(
    appraisal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get an appraisal by ID."""
    return appraisal_service.get_appraisal(db, appraisal_id, current_user)


@router.put("/{appraisal_id}", response_model=Appraisal)
def update_appraisal(
    appraisal_id: int,
    appraisal_update: AppraisalUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update an appraisal."""
    return appraisal_service.update_appraisal(db, appraisal_id, appraisal_update, current_user)


@router.delete("/{appraisal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_appraisal(
    appraisal_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete an appraisal."""
    appraisal_service.delete_appraisal(db, appraisal_id, current_user)
    return None

