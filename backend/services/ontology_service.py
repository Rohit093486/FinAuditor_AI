"""Financial ontology service layer."""

from backend.repositories.ontology_repository import OntologyRepository


class OntologyService:
    """Business logic for ontology queries and validations."""

    def __init__(self, ontology_repository: OntologyRepository) -> None:
        self._ontology_repository = ontology_repository

    async def get_possible_categories(self, ledger_name: str) -> list[str]:
        return await self._ontology_repository.get_possible_categories(ledger_name=ledger_name)

    async def validate_category(self, category: str) -> bool:
        return await self._ontology_repository.validate_category(category=category)
