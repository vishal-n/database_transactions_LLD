"""Specification pattern interface."""
from abc import ABC, abstractmethod


class Specification(ABC):
    """Abstract base class for specifications."""

    @abstractmethod
    def apply(self, query):
        """Apply the specification to a query."""
        pass
