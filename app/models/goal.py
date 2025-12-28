from sqlalchemy import Column, String, Text, Integer, ForeignKey, Date, Float
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Goal(BaseModel):
    __tablename__ = "goals"

    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), nullable=False, default="draft")
    goal_type = Column(String(50), nullable=False, default="performance")

    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    manager_id = Column(Integer, ForeignKey("users.id"), nullable=True)

    target_value = Column(Float, nullable=True)
    current_value = Column(Float, nullable=True, default=0.0)
    unit = Column(String(50), nullable=True)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    progress_notes = Column(Text, nullable=True)

    # Relationships
    user = relationship(
        "User",
        back_populates="goals",
        foreign_keys=[user_id]
    )

    manager = relationship(
        "User",
        foreign_keys=[manager_id]
    )
