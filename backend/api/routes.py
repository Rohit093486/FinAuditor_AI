"""API controllers (routes)."""

from fastapi import APIRouter, Depends, HTTPException, status

from backend.api.dependencies import (
    get_classification_service,
    get_feedback_service,
    get_financial_statement_service,
)
from backend.core.exceptions import ClassificationError, ValidationError
from backend.models.schemas import (
    FeedbackRequest,
    FeedbackResponse,
    GenerateFsRequest,
    GenerateFsResponse,
    LedgerClassificationRequest,
    LedgerClassificationResponse,
)
from backend.services.coa_classification_service import CoaClassificationService
from backend.services.feedback_service import FeedbackService
from backend.services.financial_statement_service import FinancialStatementService

router = APIRouter()


@router.post("/classify-ledger", response_model=LedgerClassificationResponse)
async def classify_ledger(
    request: LedgerClassificationRequest,
    service: CoaClassificationService = Depends(get_classification_service),
) -> LedgerClassificationResponse:
    try:
        return await service.classify(request=request)
    except ValidationError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc
    except ClassificationError as exc:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc


@router.post("/generate-fs", response_model=GenerateFsResponse)
async def generate_financial_statement(
    request: GenerateFsRequest,
    service: FinancialStatementService = Depends(get_financial_statement_service),
) -> GenerateFsResponse:
    return await service.generate(request=request)


@router.post("/feedback", response_model=FeedbackResponse)
async def submit_feedback(
    request: FeedbackRequest,
    service: FeedbackService = Depends(get_feedback_service),
) -> FeedbackResponse:
    return await service.submit(request=request)
