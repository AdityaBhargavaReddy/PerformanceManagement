from enum import Enum


class UserRole(str, Enum):
    """User roles in the system."""
    ADMIN = "admin"
    MANAGER = "manager"
    EMPLOYEE = "employee"
    HR = "hr"


class GoalStatus(str, Enum):
    """Goal status values."""
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    ON_HOLD = "on_hold"


class KRAStatus(str, Enum):
    """KRA (Key Result Area) status values."""
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class AppraisalStatus(str, Enum):
    """Appraisal status values."""
    DRAFT = "draft"
    SELF_REVIEW = "self_review"
    MANAGER_REVIEW = "manager_review"
    HR_REVIEW = "hr_review"
    COMPLETED = "completed"
    REJECTED = "rejected"


class AppraisalCycleStatus(str, Enum):
    """Appraisal cycle status values."""
    DRAFT = "draft"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class GoalType(str, Enum):
    """Goal type values."""
    PERFORMANCE = "performance"
    DEVELOPMENT = "development"
    STRETCH = "stretch"


class FeedbackStatus(str, Enum):
    """Feedback status values."""
    DRAFT = "draft"
    SUBMITTED = "submitted"
    ARCHIVED = "archived"


class FeedbackType(str, Enum):
    """Feedback type values."""
    PEER = "peer"  # Between colleagues
    UPWARD = "upward"  # Employee to manager
    DOWNWARD = "downward"  # Manager to employee
    THIRTY_SIXTY = "360"  # 360-degree feedback

