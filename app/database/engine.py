"""Database engine configuration."""

from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine


engine = create_engine(
    "postgresql://user:password@localhost/db",
    pool_size=10,
    max_overflow=20
)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
