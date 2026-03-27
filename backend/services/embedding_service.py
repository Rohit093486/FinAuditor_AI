"""Embedding generation service."""

import hashlib
import struct
from collections.abc import Sequence


class EmbeddingService:
    """Generates dense vectors for ledger strings."""

    def __init__(self, dimensions: int = 128) -> None:
        self._dimensions = dimensions

    async def generate_embedding(self, text: str) -> Sequence[float]:
        """
        Deterministic embedding stub.

        Replace this implementation with a provider SDK call in production.
        """
        digest = hashlib.sha512(text.strip().lower().encode("utf-8")).digest()
        values: list[float] = []
        for i in range(self._dimensions):
            start = (i * 4) % (len(digest) - 4)
            raw = digest[start : start + 4]
            integer = struct.unpack("I", raw)[0]
            values.append((integer % 1000) / 1000.0)
        return values
