"""Transaction filtering specifications."""

from app.core.specification import Specification
from app.models.transaction import Transaction


class CustomerSpecification(Specification):
    """Specification for filtering by customer ID."""

    def __init__(self, customer_id: str):
        self._customer_id = customer_id

    def apply(self, query):
        return query.filter(
            Transaction.customer_id == self._customer_id
        )


class DateRangeSpecification(Specification):
    """Specification for filtering by date range."""

    def __init__(self, start_date, end_date):
        self._start_date = start_date
        self._end_date = end_date

    def apply(self, query):
        return query.filter(
            Transaction.created_at.between(
                self._start_date,
                self._end_date
            )
        )


class AmountSpecification(Specification):
    """Specification for filtering by amount range."""

    def __init__(self, min_amt, max_amt):
        self._min_amt = min_amt
        self._max_amt = max_amt

    def apply(self, query):
        return query.filter(
            Transaction.amount.between(
                self._min_amt,
                self._max_amt
            )
        )


class StatusSpecification(Specification):
    """Specification for filtering by status."""

    def __init__(self, status):
        self._status = status

    def apply(self, query):
        return query.filter(
            Transaction.status == self._status
        )


class MerchantSpecification(Specification):
    """Specification for filtering by merchant."""

    def __init__(self, merchant):
        self._merchant = merchant

    def apply(self, query):
        return query.filter(
            Transaction.merchant == self._merchant
        )


class AndSpecification(Specification):
    """Composite specification that combines multiple specifications with AND logic."""

    def __init__(self, *specs):
        self._specs = specs

    def apply(self, query):
        for spec in self._specs:
            query = spec.apply(query)
        return query
