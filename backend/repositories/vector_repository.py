"""Repository for pgvector similarity search."""

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any


@dataclass
class VectorMatch:
    ledger_name: str
    category: str
    score: float


class VectorRepository:
    """Handles vector retrieval against PostgreSQL + pgvector."""

    def __init__(self, engine: Any) -> None:
        self._engine = engine

    async def search_similar_ledgers(
        self,
        tenant_id: str,
        embedding: Sequence[float],
        top_k: int,
    ) -> list[VectorMatch]:
        from sqlalchemy import text

        vector_literal = "[" + ",".join(f"{x:.6f}" for x in embedding) + "]"
        query = text(
            """
            SELECT
                ledger_name,
                category,
                1 - (embedding <=> CAST(:embedding AS vector)) AS score
            FROM ledger_embeddings
            WHERE tenant_id = :tenant_id
            ORDER BY embedding <=> CAST(:embedding AS vector)
            LIMIT :top_k
            """
        )
        async with self._engine.connect() as conn:
            result = await conn.execute(
                query,
                {
                    "tenant_id": tenant_id,
                    "embedding": vector_literal,
                    "top_k": top_k,
                },
            )
            rows = result.fetchall()

        return [
            VectorMatch(
                ledger_name=row.ledger_name,
                category=row.category,
                score=float(row.score),
            )
            for row in rows
        ]
