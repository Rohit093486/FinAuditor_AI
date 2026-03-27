"""Domain and API exception classes."""


class ClassificationError(Exception):
    """Raised when ledger classification fails."""


class ValidationError(Exception):
    """Raised when deterministic rules reject a prediction."""
