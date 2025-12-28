from sqlalchemy import Column, String, Text, Integer, ForeignKey, Float
from sqlalchemy.orm import relationship

from app.models.base import BaseModel


class KRA(BaseModel):
    """KRA (Key Result Area) model."""
    __tablename__ = "kras"

    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    status = Column(String(50), nullable=False, default="draft")
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    weight = Column(Float, nullable=False, default=0.0)  # Weight/priority of this KRA
    target_score = Column(Float, nullable=True)  # Target score (e.g., out of 5 or 10)
    achieved_score = Column(Float, nullable=True, default=0.0)
    review_notes = Column(Text, nullable=True)

    # Relationships
    user = relationship("User", back_populates="kras", foreign_keys=[user_id])

    def __repr__(self):
        return f"<KRA(id={self.id}, title={self.title}, status={self.status})>"

