from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.goal import Goal
from app.models.user import User
from app.repository.goal_repo import GoalRepository
from app.schemas.goal import GoalCreate, GoalUpdate, Goal as GoalSchema
from app.utils.constants import GoalStatus


class GoalService:
    """Goal service."""
    
    def __init__(self):
        self.goal_repo = GoalRepository()

    def create_goal(self, db: Session, goal_in: GoalCreate, current_user: User) -> Goal:
        """Create a new goal."""
        # Check permissions - users can only create goals for themselves unless they're admin/hr
        if goal_in.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to create goals for other users"
            )
        
        goal_data = goal_in.model_dump()
        return self.goal_repo.create(db, goal_data)

    def get_goal(self, db: Session, goal_id: int, current_user: User) -> Goal:
        """Get a goal by ID."""
        goal = self.goal_repo.get(db, goal_id)
        if not goal:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Goal not found"
            )
        
        # Check permissions
        if goal.user_id != current_user.id and current_user.role not in ["admin", "hr", "manager"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view this goal"
            )
        
        return goal

    def get_goals(
        self, 
        db: Session, 
        current_user: User,
        skip: int = 0, 
        limit: int = 100,
        user_id: Optional[int] = None,
        status: Optional[str] = None
    ) -> List[Goal]:
        """Get goals with optional filters."""
        # Regular users can only see their own goals
        if current_user.role == "employee":
            user_id = current_user.id
        
        if user_id:
            if status:
                return self.goal_repo.get_by_user_and_status(db, user_id, status, skip, limit)
            return self.goal_repo.get_by_user(db, user_id, skip, limit)
        
        if status:
            return self.goal_repo.get_by_status(db, status, skip, limit)
        
        filters = {}
        return self.goal_repo.get_multi(db, skip=skip, limit=limit, filters=filters)

    def update_goal(
        self, 
        db: Session, 
        goal_id: int, 
        goal_update: GoalUpdate, 
        current_user: User
    ) -> Goal:
        """Update a goal."""
        goal = self.get_goal(db, goal_id, current_user)
        
        # Check permissions - users can only update their own goals unless they're admin/hr
        if goal.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this goal"
            )
        
        update_data = goal_update.model_dump(exclude_unset=True)
        return self.goal_repo.update(db, goal, update_data)

    def delete_goal(self, db: Session, goal_id: int, current_user: User) -> bool:
        """Delete a goal."""
        goal = self.get_goal(db, goal_id, current_user)
        
        # Check permissions
        if goal.user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this goal"
            )
        
        return self.goal_repo.delete(db, goal_id)

