"""Output validation service stub."""

from backend.core.exceptions import ValidationError
from backend.models.schemas import LedgerClassificationResult


class OutputValidationService:
    """Validates generated outputs before publishing."""

    async def validate_classification(self, result: LedgerClassificationResult) -> None:
        if not result.category:
            raise ValidationError("Category must be present.")
        if not (0.0 <= result.confidence <= 1.0):
            raise ValidationError("Confidence must be between 0 and 1.")
