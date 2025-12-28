from sqlalchemy import Column, String, Text, Date
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class AppraisalCycle(BaseModel):
    """Appraisal Cycle model."""
    __tablename__ = "appraisal_cycles"

    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), nullable=False, default="draft")
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    self_review_deadline = Column(Date, nullable=True)
    manager_review_deadline = Column(Date, nullable=True)
    hr_review_deadline = Column(Date, nullable=True)

    # Relationships
    appraisals = relationship("Appraisal", back_populates="cycle", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<AppraisalCycle(id={self.id}, name={self.name}, status={self.status})>"

