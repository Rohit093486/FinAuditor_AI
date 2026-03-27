"""Financial statement generation service stub."""

from backend.models.schemas import GenerateFsRequest, GenerateFsResponse


class FinancialStatementService:
    """Stubbed service for statement generation pipeline."""

    async def generate(self, request: GenerateFsRequest) -> GenerateFsResponse:
        # Placeholder for statement aggregation + disclosure mapping.
        return GenerateFsResponse(
            tenant_id=request.tenant_id,
            period=request.period,
            statement={"status": "stub", "line_items": [], "totals": {}},
        )
