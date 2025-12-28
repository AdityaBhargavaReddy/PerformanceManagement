from fastapi import HTTPException, status
from typing import List

from app.models.user import User
from app.utils.constants import UserRole


def require_role(allowed_roles: List[UserRole]):
    """Decorator to require specific roles for an endpoint."""
    def decorator(func):
        def wrapper(current_user: User, *args, **kwargs):
            if current_user.role not in [role.value for role in allowed_roles]:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Not enough permissions"
                )
            return func(current_user, *args, **kwargs)
        return wrapper
    return decorator


def check_role(user: User, allowed_roles: List[UserRole]) -> bool:
    """Check if user has one of the allowed roles."""
    return user.role in [role.value for role in allowed_roles]


def is_admin(user: User) -> bool:
    """Check if user is admin."""
    return user.role == UserRole.ADMIN.value


def is_manager(user: User) -> bool:
    """Check if user is manager."""
    return user.role == UserRole.MANAGER.value


def is_hr(user: User) -> bool:
    """Check if user is HR."""
    return user.role == UserRole.HR.value


def can_manage_user(current_user: User, target_user: User) -> bool:
    """Check if current user can manage target user."""
    if is_admin(current_user):
        return True
    if is_hr(current_user):
        return True
    if is_manager(current_user) and current_user.id == target_user.manager_id:
        return True
    return False

