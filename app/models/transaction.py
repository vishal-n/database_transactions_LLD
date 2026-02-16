"""DB Schema - Transaction model."""

from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Transaction(Base):
    """Transaction model representing a database transaction."""

    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True)
    customer_id = Column(String, index=True)
    amount = Column(Float)
    status = Column(String, index=True)
    merchant = Column(String, index=True)
    created_at = Column(DateTime, index=True)
