from sqlalchemy import Column, String, Text, Integer, ForeignKey, Float, Boolean
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class Feedback(BaseModel):
    """Feedback model."""
    __tablename__ = "feedbacks"

    title = Column(String(255), nullable=False)
    content = Column(Text, nullable=False)
    feedback_type = Column(String(50), nullable=False, default="peer")  # peer, upward, downward, 360
    from_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    to_user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(String(50), nullable=False, default="draft")  # draft, submitted, archived
    rating = Column(Float, nullable=True)  # Optional rating (e.g., 1-5)
    is_anonymous = Column(Boolean, default=False, nullable=False)
    
    # Optional relationships to goals, KRAs, or appraisals
    goal_id = Column(Integer, ForeignKey("goals.id"), nullable=True)
    kra_id = Column(Integer, ForeignKey("kras.id"), nullable=True)
    appraisal_id = Column(Integer, ForeignKey("appraisals.id"), nullable=True)

    # Relationships
    from_user = relationship("User", foreign_keys=[from_user_id], backref="sent_feedbacks")
    to_user = relationship("User", foreign_keys=[to_user_id], backref="received_feedbacks")
    goal = relationship("Goal", foreign_keys=[goal_id])
    kra = relationship("KRA", foreign_keys=[kra_id])
    appraisal = relationship("Appraisal", foreign_keys=[appraisal_id])

    def __repr__(self):
        return f"<Feedback(id={self.id}, from_user_id={self.from_user_id}, to_user_id={self.to_user_id}, status={self.status})>"

