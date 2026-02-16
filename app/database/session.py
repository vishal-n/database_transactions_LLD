"""Database session dependency for FastAPI."""

from fastapi import Depends
from sqlalchemy.orm import Session
from app.database.engine import SessionLocal


def get_db():
    """Dependency function to get database session."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
