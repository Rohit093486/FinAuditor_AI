"""Ingestion service stub for ledger data feeds."""


class IngestionService:
    """Placeholder for ingestion workflows (Kafka/S3/API)."""

    async def ingest(self, payload: dict) -> dict:
        return {"status": "stub", "ingested_records": len(payload.get("records", []))}
