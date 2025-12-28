from sqlalchemy import Column, String, Boolean, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class User(BaseModel):
    __tablename__ = "users"

    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    role = Column(String(50), nullable=False, default="employee")
    employee_id = Column(String(100), unique=True, index=True, nullable=True)
    department = Column(String(255), nullable=True)
    position = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    manager_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    bio = Column(Text, nullable=True)

    # Relationships
    manager = relationship(
        "User",
        remote_side="User.id",
        backref="direct_reports",
        foreign_keys=[manager_id]
    )

    goals = relationship(
        "Goal",
        back_populates="user",
        foreign_keys="Goal.user_id",
        cascade="all, delete-orphan"
    )

    kras = relationship("KRA", back_populates="user", cascade="all, delete-orphan")

    appraisals = relationship(
        "Appraisal",
        back_populates="user",
        foreign_keys="Appraisal.user_id",
        cascade="all, delete-orphan"
    )

    created_appraisals = relationship(
        "Appraisal",
        back_populates="reviewer",
        foreign_keys="Appraisal.reviewer_id"
    )
