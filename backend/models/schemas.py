"""Pydantic schemas used by APIs and services."""

from typing import Any

from pydantic import BaseModel, Field


class LedgerClassificationRequest(BaseModel):
    tenant_id: str = Field(..., min_length=2, max_length=64)
    ledger_name: str = Field(..., min_length=2, max_length=256)


class SimilarMapping(BaseModel):
    ledger_name: str
    category: str
    score: float


class LedgerClassificationResult(BaseModel):
    category: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    explanation: str
    applied_rules: list[str] = Field(default_factory=list)
    retrieved_examples: list[SimilarMapping] = Field(default_factory=list)


class LedgerClassificationResponse(BaseModel):
    tenant_id: str
    ledger_name: str
    result: LedgerClassificationResult


class GenerateFsRequest(BaseModel):
    tenant_id: str
    period: str
    trial_balance: list[dict[str, Any]] = Field(default_factory=list)


class GenerateFsResponse(BaseModel):
    tenant_id: str
    period: str
    statement: dict[str, Any]


class FeedbackRequest(BaseModel):
    tenant_id: str
    ledger_name: str
    predicted_category: str
    actual_category: str
    notes: str | None = None


class FeedbackResponse(BaseModel):
    status: str
    message: str


class LlmClassificationOutput(BaseModel):
    category: str
    confidence: float
    explanation: str
