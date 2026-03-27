"""Deterministic post-LLM validation rules."""

from backend.core.exceptions import ValidationError


class RuleEngineService:
    """Enforces deterministic accounting classification constraints."""

    async def validate(
        self,
        ledger_name: str,
        category: str,
        allowed_categories: list[str],
    ) -> list[str]:
        applied: list[str] = []

        if allowed_categories and category not in allowed_categories:
            raise ValidationError(
                f"Category '{category}' is not within ontology-allowed categories: {allowed_categories}"
            )

        lowered = ledger_name.lower()
        if "prepaid" in lowered and category != "Current Asset":
            raise ValidationError("Ledgers with 'prepaid' must be classified as Current Asset.")
        if "depreciation" in lowered and category != "Expense":
            raise ValidationError("Ledgers with 'depreciation' must be classified as Expense.")

        if "receivable" in lowered:
            applied.append("asset_vs_expense: receivable -> asset family")
        if "payable" in lowered:
            applied.append("current_vs_non_current: payable -> liability family")

        applied.append("ontology_constraint_check")
        return applied
