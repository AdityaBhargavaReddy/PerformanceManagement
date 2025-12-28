from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.security import get_current_active_user
from app.models.user import User
from app.schemas.kra import KRA, KRACreate, KRAUpdate
from app.services.kra_service import KRAService

router = APIRouter(prefix="/kras", tags=["kras"])
kra_service = KRAService()


@router.post("", response_model=KRA, status_code=status.HTTP_201_CREATED)
def create_kra(
    kra_in: KRACreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Create a new KRA."""
    return kra_service.create_kra(db, kra_in, current_user)


@router.get("", response_model=List[KRA])
def get_kras(
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=100),
    user_id: Optional[int] = Query(None),
    status: Optional[str] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get KRAs with optional filters."""
    return kra_service.get_kras(db, current_user, skip, limit, user_id, status)


@router.get("/{kra_id}", response_model=KRA)
def get_kra(
    kra_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Get a KRA by ID."""
    return kra_service.get_kra(db, kra_id, current_user)


@router.put("/{kra_id}", response_model=KRA)
def update_kra(
    kra_id: int,
    kra_update: KRAUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Update a KRA."""
    return kra_service.update_kra(db, kra_id, kra_update, current_user)


@router.delete("/{kra_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_kra(
    kra_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Delete a KRA."""
    kra_service.delete_kra(db, kra_id, current_user)
    return None

