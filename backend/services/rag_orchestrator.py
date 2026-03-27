"""RAG prompt orchestration for classification."""

from backend.models.schemas import SimilarMapping


class RagOrchestrator:
    """Builds prompts from retrieval and ontology context."""

    async def build_classification_prompt(
        self,
        ledger_name: str,
        similar_mappings: list[SimilarMapping],
        possible_categories: list[str],
        regulatory_definitions: dict[str, str],
    ) -> str:
        mappings_text = "\n".join(
            f"- Ledger: {m.ledger_name} | Category: {m.category} | Score: {m.score}"
            for m in similar_mappings
        ) or "- No similar mappings found."

        definitions_text = "\n".join(
            f"- {category}: {definition}"
            for category, definition in regulatory_definitions.items()
        ) or "- No definitions found."

        category_text = ", ".join(possible_categories) if possible_categories else "No restrictions"

        return f"""
You are a financial classification engine for Schedule III (India).

Ledger to classify: {ledger_name}

Allowed ontology categories: {category_text}

Similar historical mappings:
{mappings_text}

Regulatory definitions:
{definitions_text}

Rules:
- Respect ontology categories when available.
- Use Schedule III definitions.
- Return strict JSON with keys: category, confidence, explanation.
- confidence must be between 0 and 1.
""".strip()
