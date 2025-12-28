# Import all models so they're registered with SQLAlchemy
from app.models.base import BaseModel
from app.models.user import User
from app.models.goal import Goal
from app.models.kra import KRA
from app.models.appraisal_cycle import AppraisalCycle
from app.models.appraisal import Appraisal
from app.models.feedback import Feedback

__all__ = [
    "BaseModel",
    "User",
    "Goal",
    "KRA",
    "AppraisalCycle",
    "Appraisal",
    "Feedback",
]
