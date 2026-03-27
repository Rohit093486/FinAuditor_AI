"""End-to-end CoA classification service."""

import logging

from backend.core.exceptions import ClassificationError, ValidationError
from backend.models.schemas import (
    LedgerClassificationRequest,
    LedgerClassificationResponse,
    LedgerClassificationResult,
)
from backend.repositories.schedule_repository import ScheduleRepository
from backend.services.embedding_service import EmbeddingService
from backend.services.llm_gateway import BaseLlmGateway
from backend.services.ontology_service import OntologyService
from backend.services.rag_orchestrator import RagOrchestrator
from backend.services.retrieval_service import SemanticRetrievalService
from backend.services.rule_engine_service import RuleEngineService

logger = logging.getLogger(__name__)


class CoaClassificationService:
    """Coordinates retrieval, ontology, LLM and deterministic validation."""

    def __init__(
        self,
        embedding_service: EmbeddingService,
        retrieval_service: SemanticRetrievalService,
        ontology_service: OntologyService,
        schedule_repository: ScheduleRepository,
        rag_orchestrator: RagOrchestrator,
        llm_gateway: BaseLlmGateway,
        rule_engine_service: RuleEngineService,
        top_k: int,
    ) -> None:
        self._embedding_service = embedding_service
        self._retrieval_service = retrieval_service
        self._ontology_service = ontology_service
        self._schedule_repository = schedule_repository
        self._rag_orchestrator = rag_orchestrator
        self._llm_gateway = llm_gateway
        self._rule_engine_service = rule_engine_service
        self._top_k = top_k

    async def classify(self, request: LedgerClassificationRequest) -> LedgerClassificationResponse:
        logger.info("starting_classification", extra={"request_id": request.tenant_id})

        try:
            embedding = await self._embedding_service.generate_embedding(request.ledger_name)
            similar_mappings = await self._retrieval_service.retrieve_similar(
                tenant_id=request.tenant_id,
                embedding=list(embedding),
                top_k=self._top_k,
            )
            possible_categories = await self._ontology_service.get_possible_categories(
                ledger_name=request.ledger_name
            )

            categories_to_describe = (
                possible_categories if possible_categories else list({m.category for m in similar_mappings})
            )
            regulatory_definitions: dict[str, str] = {}
            for category in categories_to_describe:
                regulatory_definitions[category] = await self._schedule_repository.get_definition(category)

            prompt = await self._rag_orchestrator.build_classification_prompt(
                ledger_name=request.ledger_name,
                similar_mappings=similar_mappings,
                possible_categories=possible_categories,
                regulatory_definitions=regulatory_definitions,
            )
            llm_output = await self._llm_gateway.classify(prompt=prompt)
            category_is_valid = await self._ontology_service.validate_category(llm_output.category)
            if not category_is_valid:
                raise ValidationError(f"LLM returned invalid ontology category: {llm_output.category}")

            applied_rules = await self._rule_engine_service.validate(
                ledger_name=request.ledger_name,
                category=llm_output.category,
                allowed_categories=possible_categories,
            )
        except ValidationError:
            logger.exception("classification_validation_failed", extra={"request_id": request.tenant_id})
            raise
        except Exception as exc:
            logger.exception("classification_failed", extra={"request_id": request.tenant_id})
            raise ClassificationError("Failed to classify ledger.") from exc

        return LedgerClassificationResponse(
            tenant_id=request.tenant_id,
            ledger_name=request.ledger_name,
            result=LedgerClassificationResult(
                category=llm_output.category,
                confidence=llm_output.confidence,
                explanation=llm_output.explanation,
                applied_rules=applied_rules,
                retrieved_examples=similar_mappings,
            ),
        )
