"""Agent adapter for CoA classification."""

from backend.models.schemas import LedgerClassificationRequest, LedgerClassificationResponse
from backend.services.coa_classification_service import CoaClassificationService


class CoaClassificationAgent:
    """Thin agent wrapper around classification service."""

    def __init__(self, service: CoaClassificationService) -> None:
        self._service = service

    async def run(self, request: LedgerClassificationRequest) -> LedgerClassificationResponse:
        return await self._service.classify(request=request)
