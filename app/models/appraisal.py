from sqlalchemy import Column, String, Text, Integer, ForeignKey, Float, Date, JSON
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Appraisal(BaseModel):
    """Appraisal model."""
    __tablename__ = "appraisals"

    status = Column(String(50), nullable=False, default="draft")
    cycle_id = Column(Integer, ForeignKey("appraisal_cycles.id"), nullable=False)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reviewer_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    
    # Self Review
    self_review_comments = Column(Text, nullable=True)
    self_review_rating = Column(Float, nullable=True)
    self_review_submitted_at = Column(Date, nullable=True)
    
    # Manager Review
    manager_review_comments = Column(Text, nullable=True)
    manager_review_rating = Column(Float, nullable=True)
    manager_review_submitted_at = Column(Date, nullable=True)
    
    # HR Review
    hr_review_comments = Column(Text, nullable=True)
    hr_review_rating = Column(Float, nullable=True)
    hr_review_submitted_at = Column(Date, nullable=True)
    
    # Final rating and feedback
    final_rating = Column(Float, nullable=True)
    final_comments = Column(Text, nullable=True)
    
    # Additional data (JSON field for flexibility)
    additional_data = Column(JSON, nullable=True)

    # Relationships
    cycle = relationship("AppraisalCycle", back_populates="appraisals", foreign_keys=[cycle_id])
    user = relationship("User", back_populates="appraisals", foreign_keys=[user_id])
    reviewer = relationship("User", back_populates="created_appraisals", foreign_keys=[reviewer_id])

    def __repr__(self):
        return f"<Appraisal(id={self.id}, user_id={self.user_id}, status={self.status})>"

