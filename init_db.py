"""
Database initialization script.
Creates all database tables.
"""
from app.db.base import Base
from app.db.session import engine

# Import all models so SQLAlchemy knows about them
from app.models import User, Goal, KRA, Appraisal, AppraisalCycle, Feedback

if __name__ == "__main__":
    # Create all tables
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✓ Tables created successfully!")

