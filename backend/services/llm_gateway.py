"""LLM gateway abstraction for model providers."""

import json
from abc import ABC, abstractmethod

import httpx

from backend.core.config import Settings
from backend.models.schemas import LlmClassificationOutput


class BaseLlmGateway(ABC):
    """Abstract base for LLM providers."""

    @abstractmethod
    async def classify(self, prompt: str) -> LlmClassificationOutput:
        """Classify ledger from a prompt."""


class LocalLlmGateway(BaseLlmGateway):
    """Adapter for local model endpoints (Ollama-like)."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def classify(self, prompt: str) -> LlmClassificationOutput:
        payload = {"model": self._settings.llm_model, "prompt": prompt, "stream": False}
        async with httpx.AsyncClient(timeout=self._settings.request_timeout_seconds) as client:
            response = await client.post(self._settings.local_llm_url, json=payload)
            response.raise_for_status()
            raw_text = response.json().get("response", "{}")
        return LlmClassificationOutput.model_validate(json.loads(raw_text))


class OpenAiLlmGateway(BaseLlmGateway):
    """Adapter for OpenAI models via REST."""

    def __init__(self, settings: Settings) -> None:
        self._settings = settings

    async def classify(self, prompt: str) -> LlmClassificationOutput:
        payload = {
            "model": self._settings.llm_model,
            "input": prompt,
        }
        headers = {
            "Authorization": f"Bearer {self._settings.openai_api_key}",
            "Content-Type": "application/json",
        }
        async with httpx.AsyncClient(timeout=self._settings.request_timeout_seconds) as client:
            response = await client.post("https://api.openai.com/v1/responses", json=payload, headers=headers)
            response.raise_for_status()
            raw_output = response.json()

        text = raw_output["output"][0]["content"][0]["text"]
        return LlmClassificationOutput.model_validate(json.loads(text))


class MockLlmGateway(BaseLlmGateway):
    """Deterministic local classifier for offline development."""

    async def classify(self, prompt: str) -> LlmClassificationOutput:
        lowered = prompt.lower()
        if "prepaid" in lowered or "receivable" in lowered:
            return LlmClassificationOutput(
                category="Current Asset",
                confidence=0.91,
                explanation="Ledger semantics align with near-term asset realization.",
            )
        if "depreciation" in lowered or "expense" in lowered:
            return LlmClassificationOutput(
                category="Expense",
                confidence=0.9,
                explanation="Ledger reflects cost recognition rather than asset accumulation.",
            )
        if "borrow" in lowered or "loan" in lowered:
            return LlmClassificationOutput(
                category="Non-Current Liability",
                confidence=0.86,
                explanation="Long-horizon funding obligation pattern detected.",
            )
        return LlmClassificationOutput(
            category="Current Asset",
            confidence=0.72,
            explanation="Fallback classification selected by deterministic mock logic.",
        )


def get_llm_gateway(settings: Settings) -> BaseLlmGateway:
    """Factory for provider-specific gateway implementation."""
    if settings.llm_provider == "openai":
        return OpenAiLlmGateway(settings=settings)
    if settings.llm_provider == "mock":
        return MockLlmGateway()
    return LocalLlmGateway(settings=settings)
