from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models import Attendance, ClassSession, EngagementEvent, EngagementLevel, User, UserRole


def init_db(db: Session):
    """Initialize database with tables only. No demo data in production."""
    
    # Check if any users exist - if so, skip initialization
    if db.query(User).count() > 0:
        return
    
    # Only create tables - no demo data
    # Admin accounts should be created manually via API or Shell
    # This prevents demo credentials in production
    pass

