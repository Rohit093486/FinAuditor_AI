"""Repository for Neo4j ontology operations."""
from typing import Any


class OntologyRepository:
    """Read/write operations for financial ontology in Neo4j."""

    def __init__(self, driver: Any) -> None:
        self._driver = driver

    async def get_possible_categories(self, ledger_name: str) -> list[str]:
        query = """
        MATCH (l:Ledger {name: $ledger_name})-[:BELONGS_TO]->(c:Category)
        RETURN DISTINCT c.name AS category
        """
        async with self._driver.session() as session:
            result = await session.run(query, ledger_name=ledger_name)
            records = await result.data()
        return [record["category"] for record in records]

    async def validate_category(self, category: str) -> bool:
        query = """
        MATCH (c:Category {name: $category})
        RETURN count(c) > 0 AS is_valid
        """
        async with self._driver.session() as session:
            result = await session.run(query, category=category)
            record = await result.single()
        return bool(record and record["is_valid"])
