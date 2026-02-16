"""API routes for transaction endpoints."""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dto.filter_request import TransactionFilterRequest
from app.services.transaction_service import TransactionService
from app.repositories.transaction_repository import TransactionRepository
from app.database.session import get_db

router = APIRouter()

# Initialize repository and service
repo = TransactionRepository()
service = TransactionService(repo)


@router.get("/transactions")
def fetch_transactions(
    filter: TransactionFilterRequest = Depends(),
    db: Session = Depends(get_db)
):
    """Fetch transactions based on filter criteria."""
    return service.fetch_transactions(
        db,
        filter
    )
