"""Semantic retrieval service."""

from backend.models.schemas import SimilarMapping
from backend.repositories.vector_repository import VectorRepository


class SemanticRetrievalService:
    """Wraps vector repository for domain-specific retrieval."""

    def __init__(self, vector_repository: VectorRepository) -> None:
        self._vector_repository = vector_repository

    async def retrieve_similar(
        self,
        tenant_id: str,
        embedding: list[float],
        top_k: int,
    ) -> list[SimilarMapping]:
        matches = await self._vector_repository.search_similar_ledgers(
            tenant_id=tenant_id,
            embedding=embedding,
            top_k=top_k,
        )
        return [
            SimilarMapping(
                ledger_name=match.ledger_name,
                category=match.category,
                score=round(match.score, 4),
            )
            for match in matches
        ]
