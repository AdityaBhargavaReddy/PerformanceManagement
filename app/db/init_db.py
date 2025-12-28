"""
Database initialization script.
Creates all tables if they don't exist.
"""
from app.db.base import Base
from app.db.session import engine
from app.models import user, goal, kra, appraisal, appraisal_cycle, feedback  # noqa: F401


def init_db():
    """Initialize database by creating all tables."""
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()

