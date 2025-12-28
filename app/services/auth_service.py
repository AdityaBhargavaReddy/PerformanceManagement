from datetime import timedelta
from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.core.config import settings
from app.core.security import verify_password, get_password_hash, create_access_token
from app.models.user import User
from app.repository.user_repo import UserRepository
from app.schemas.token import Token
from app.schemas.user import UserCreate, User as UserSchema


class AuthService:
    """Authentication service."""
    
    def __init__(self):
        self.user_repo = UserRepository()

    def authenticate_user(self, db: Session, email: str, password: str) -> User | None:
        """Authenticate a user with email and password."""
        user = self.user_repo.get_by_email(db, email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    def login(self, db: Session, email: str, password: str) -> Token:
        """Login user and return access token."""
        user = self.authenticate_user(db, email, password)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        if not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="User account is inactive"
            )
        
        access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.email}, expires_delta=access_token_expires
        )
        return Token(access_token=access_token, token_type="bearer")

    def create_user(self, db: Session, user_in: UserCreate) -> User:
        """Create a new user."""
        # Check if user already exists
        existing_user = self.user_repo.get_by_email(db, user_in.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
        
        # Hash password
        hashed_password = get_password_hash(user_in.password)
        
        # Create user
        user_data = user_in.model_dump(exclude={"password"})
        user_data["hashed_password"] = hashed_password
        
        return self.user_repo.create(db, user_data)

