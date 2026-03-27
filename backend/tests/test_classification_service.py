"""Unit tests for CoA classification service."""

import pytest

from backend.models.schemas import (
    LedgerClassificationRequest,
    LlmClassificationOutput,
    SimilarMapping,
)
from backend.services.coa_classification_service import CoaClassificationService


class StubEmbeddingService:
    async def generate_embedding(self, text: str):
        return [0.1, 0.2, 0.3]


class StubRetrievalService:
    async def retrieve_similar(self, tenant_id: str, embedding: list[float], top_k: int):
        return [SimilarMapping(ledger_name="Trade Receivable", category="Current Asset", score=0.91)]


class StubOntologyService:
    async def get_possible_categories(self, ledger_name: str):
        return ["Current Asset", "Non-Current Asset"]

    async def validate_category(self, category: str):
        return category in {"Current Asset", "Non-Current Asset", "Expense"}


class StubScheduleRepository:
    async def get_definition(self, category: str):
        return f"{category} definition"


class StubRagOrchestrator:
    async def build_classification_prompt(self, **kwargs):
        return "prompt"


class StubLlmGateway:
    async def classify(self, prompt: str):
        return LlmClassificationOutput(
            category="Current Asset",
            confidence=0.92,
            explanation="Matches receivable-like semantics and current horizon.",
        )


class StubRuleEngine:
    async def validate(self, ledger_name: str, category: str, allowed_categories: list[str]):
        return ["ontology_constraint_check"]


@pytest.mark.asyncio
async def test_classification_success():
    service = CoaClassificationService(
        embedding_service=StubEmbeddingService(),
        retrieval_service=StubRetrievalService(),
        ontology_service=StubOntologyService(),
        schedule_repository=StubScheduleRepository(),
        rag_orchestrator=StubRagOrchestrator(),
        llm_gateway=StubLlmGateway(),
        rule_engine_service=StubRuleEngine(),
        top_k=5,
    )
    request = LedgerClassificationRequest(tenant_id="tenant-1", ledger_name="Advance to Vendor")
    response = await service.classify(request=request)

    assert response.result.category == "Current Asset"
    assert response.result.confidence > 0.8
