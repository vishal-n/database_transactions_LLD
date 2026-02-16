"""Transaction filter request DTO."""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class TransactionFilterRequest(BaseModel):
    """Request model for filtering transactions."""

    customer_id: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    min_amount: Optional[float] = None
    max_amount: Optional[float] = None
    status: Optional[str] = None
    merchant: Optional[str] = None
