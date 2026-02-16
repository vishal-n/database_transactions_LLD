"""Transaction repository for data access."""

from app.models.transaction import Transaction
from app.specifications.builder import TransactionSpecificationBuilder


class TransactionRepository:
    """Repository for transaction data access operations."""

    def get_transactions(self, session, filter_request):
        """Get transactions filtered by the provided filter request."""
        base_query = session.query(Transaction)

        spec = TransactionSpecificationBuilder.build(
            filter_request
        )

        final_query = spec.apply(base_query)

        return final_query.all()
