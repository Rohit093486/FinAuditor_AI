"""Dependency wiring for FastAPI routes."""

from functools import lru_cache
from typing import Any

from backend.core.config import Settings, get_settings
from backend.repositories.ontology_repository import OntologyRepository
from backend.repositories.schedule_repository import ScheduleRepository
from backend.repositories.vector_repository import VectorRepository
from backend.services.coa_classification_service import CoaClassificationService
from backend.services.embedding_service import EmbeddingService
from backend.services.feedback_service import FeedbackService
from backend.services.financial_statement_service import FinancialStatementService
from backend.services.llm_gateway import get_llm_gateway
from backend.services.ontology_service import OntologyService
from backend.services.rag_orchestrator import RagOrchestrator
from backend.services.retrieval_service import SemanticRetrievalService
from backend.services.rule_engine_service import RuleEngineService


@lru_cache(maxsize=1)
def get_engine() -> Any:
    from sqlalchemy.ext.asyncio import create_async_engine

    settings = get_settings()
    return create_async_engine(settings.postgres_dsn, future=True, pool_pre_ping=True)


@lru_cache(maxsize=1)
def get_neo4j_driver():
    from neo4j import AsyncGraphDatabase

    settings = get_settings()
    return AsyncGraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )


def get_classification_service() -> CoaClassificationService:
    settings: Settings = get_settings()
    vector_repository = VectorRepository(engine=get_engine())
    retrieval_service = SemanticRetrievalService(vector_repository=vector_repository)
    ontology_repository = OntologyRepository(driver=get_neo4j_driver())
    ontology_service = OntologyService(ontology_repository=ontology_repository)

    return CoaClassificationService(
        embedding_service=EmbeddingService(),
        retrieval_service=retrieval_service,
        ontology_service=ontology_service,
        schedule_repository=ScheduleRepository(),
        rag_orchestrator=RagOrchestrator(),
        llm_gateway=get_llm_gateway(settings=settings),
        rule_engine_service=RuleEngineService(),
        top_k=settings.vector_top_k,
    )


def get_financial_statement_service() -> FinancialStatementService:
    return FinancialStatementService()


def get_feedback_service() -> FeedbackService:
    return FeedbackService()
