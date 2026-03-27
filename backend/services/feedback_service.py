"""Feedback service for human-in-the-loop corrections."""

from backend.models.schemas import FeedbackRequest, FeedbackResponse


class FeedbackService:
    """Handles persistence and event emission for feedback."""

    async def submit(self, request: FeedbackRequest) -> FeedbackResponse:
        # Placeholder for Kafka publish + database persistence.
        return FeedbackResponse(status="accepted", message="Feedback queued for model improvement.")
