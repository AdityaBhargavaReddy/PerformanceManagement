from typing import List, Optional
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.feedback import Feedback
from app.models.user import User
from app.repository.feedback_repo import FeedbackRepository
from app.schemas.feedback import FeedbackCreate, FeedbackUpdate, Feedback as FeedbackSchema
from app.utils.constants import FeedbackStatus, FeedbackType


class FeedbackService:
    """Feedback service."""
    
    def __init__(self):
        self.feedback_repo = FeedbackRepository()

    def create_feedback(self, db: Session, feedback_in: FeedbackCreate, current_user: User) -> Feedback:
        """Create a new feedback."""
        # Users cannot give feedback to themselves
        if feedback_in.to_user_id == current_user.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot give feedback to yourself"
            )
        
        # Check if user exists (basic validation - you might want to add user existence check)
        feedback_data = feedback_in.model_dump()
        feedback_data["from_user_id"] = current_user.id
        
        return self.feedback_repo.create(db, feedback_data)

    def get_feedback(self, db: Session, feedback_id: int, current_user: User) -> Feedback:
        """Get a feedback by ID."""
        feedback = self.feedback_repo.get(db, feedback_id)
        if not feedback:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Feedback not found"
            )
        
        # Check permissions - users can see feedback they sent or received
        # Admin/HR can see all feedbacks
        if (feedback.from_user_id != current_user.id and 
            feedback.to_user_id != current_user.id and 
            current_user.role not in ["admin", "hr"]):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to view this feedback"
            )
        
        return feedback

    def get_feedbacks(
        self, 
        db: Session, 
        current_user: User,
        skip: int = 0, 
        limit: int = 100,
        from_user_id: Optional[int] = None,
        to_user_id: Optional[int] = None,
        status: Optional[str] = None,
        feedback_type: Optional[str] = None
    ) -> List[Feedback]:
        """Get feedbacks with optional filters."""
        # Regular users can only see feedbacks they sent or received
        if current_user.role == "employee":
            if from_user_id and from_user_id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Not authorized to view other users' sent feedbacks"
                )
            if to_user_id and to_user_id != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="Not authorized to view other users' received feedbacks"
                )
            
            # If no specific filters, default to showing user's own feedbacks
            if not from_user_id and not to_user_id:
                from_user_id = current_user.id
        
        # Apply filters
        feedbacks = []
        if from_user_id:
            feedbacks = self.feedback_repo.get_by_from_user(db, from_user_id, 0, limit * 2)
        elif to_user_id:
            feedbacks = self.feedback_repo.get_by_to_user(db, to_user_id, 0, limit * 2)
        elif current_user.role in ["admin", "hr"]:
            filters = {}
            feedbacks = self.feedback_repo.get_multi(db, skip=0, limit=limit * 2, filters=filters)
        else:
            # For employees without filters, get both sent and received
            sent = self.feedback_repo.get_by_from_user(db, current_user.id, 0, limit)
            received = self.feedback_repo.get_by_to_user(db, current_user.id, 0, limit)
            # Combine and deduplicate
            all_feedbacks = {f.id: f for f in sent + received}
            feedbacks = list(all_feedbacks.values())
        
        # Apply additional filters
        if status:
            feedbacks = [f for f in feedbacks if f.status == status]
        if feedback_type:
            feedbacks = [f for f in feedbacks if f.feedback_type == feedback_type]
        
        # Apply pagination
        return feedbacks[skip:skip + limit]

    def update_feedback(
        self, 
        db: Session, 
        feedback_id: int, 
        feedback_update: FeedbackUpdate, 
        current_user: User
    ) -> Feedback:
        """Update a feedback."""
        feedback = self.get_feedback(db, feedback_id, current_user)
        
        # Only the sender can update feedback, or admin/hr
        if feedback.from_user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to update this feedback"
            )
        
        # Cannot update submitted feedbacks (unless admin/hr)
        if feedback.status == "submitted" and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Cannot update submitted feedback"
            )
        
        update_data = feedback_update.model_dump(exclude_unset=True)
        
        return self.feedback_repo.update(db, feedback, update_data)

    def delete_feedback(self, db: Session, feedback_id: int, current_user: User) -> bool:
        """Delete a feedback."""
        feedback = self.get_feedback(db, feedback_id, current_user)
        
        # Only the sender can delete feedback, or admin/hr
        if feedback.from_user_id != current_user.id and current_user.role not in ["admin", "hr"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to delete this feedback"
            )
        
        return self.feedback_repo.delete(db, feedback_id)

    def submit_feedback(self, db: Session, feedback_id: int, current_user: User) -> Feedback:
        """Submit a feedback (change status from draft to submitted)."""
        feedback = self.get_feedback(db, feedback_id, current_user)
        
        # Only the sender can submit feedback
        if feedback.from_user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Not authorized to submit this feedback"
            )
        
        if feedback.status != "draft":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only draft feedbacks can be submitted"
            )
        
        update_data = {"status": "submitted"}
        return self.feedback_repo.update(db, feedback, update_data)

