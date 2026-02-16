"""Builder for creating transaction specifications."""

from app.dto.filter_request import TransactionFilterRequest
from app.specifications.transaction_specifications import (
    CustomerSpecification,
    DateRangeSpecification,
    AmountSpecification,
    StatusSpecification,
    MerchantSpecification,
    AndSpecification
)


class TransactionSpecificationBuilder:
    """Builder class for constructing transaction specifications from filter requests."""

    @staticmethod
    def build(filter_request: TransactionFilterRequest):
        """Build a composite specification from a filter request."""
        specs = []

        if filter_request.customer_id:
            specs.append(
                CustomerSpecification(
                    filter_request.customer_id
                )
            )

        if filter_request.start_date and filter_request.end_date:
            specs.append(
                DateRangeSpecification(
                    filter_request.start_date,
                    filter_request.end_date
                )
            )

        if filter_request.min_amount and filter_request.max_amount:
            specs.append(
                AmountSpecification(
                    filter_request.min_amount,
                    filter_request.max_amount
                )
            )

        if filter_request.status:
            specs.append(
                StatusSpecification(filter_request.status)
            )

        if filter_request.merchant:
            specs.append(
                MerchantSpecification(filter_request.merchant)
            )

        return AndSpecification(*specs)
