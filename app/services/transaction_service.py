"""Transaction service for business logic."""

from app.repositories.transaction_repository import TransactionRepository


class TransactionService:
    """Service for transaction-related business logic."""

    def __init__(self, repo: TransactionRepository):
        self.repo = repo

    def fetch_transactions(self, session, filter_request):
        """Fetch transactions based on filter criteria."""
        return self.repo.get_transactions(
            session,
            filter_request
        )
