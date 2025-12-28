from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema."""
    email: EmailStr
    full_name: str
    employee_id: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    phone: Optional[str] = None
    manager_id: Optional[int] = None
    bio: Optional[str] = None

    # ✅ Convert 0 → None automatically
    @field_validator("manager_id", mode="before")
    @classmethod
    def normalize_manager_id(cls, v):
        if v in (0, "0", ""):
            return None
        return v


class UserCreate(UserBase):
    """User creation schema."""
    password: str
    role: str = "employee"


class UserUpdate(BaseModel):
    """User update schema."""
    full_name: Optional[str] = None
    department: Optional[str] = None
    position: Optional[str] = None
    phone: Optional[str] = None
    manager_id: Optional[int] = None
    bio: Optional[str] = None
    is_active: Optional[bool] = None
    role: Optional[str] = None

    # ✅ Same fix for updates
    @field_validator("manager_id", mode="before")
    @classmethod
    def normalize_manager_id(cls, v):
        if v in (0, "0", ""):
            return None
        return v


class UserInDB(UserBase):
    """User in database schema."""
    id: int
    is_active: bool
    role: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class User(UserInDB):
    """User response schema."""
    pass


class UserLogin(BaseModel):
    """User login schema."""
    email: EmailStr
    password: str
