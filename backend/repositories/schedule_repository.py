"""Repository for Schedule III regulatory definitions."""

SCHEDULE_III_DEFINITIONS: dict[str, str] = {
    "Current Asset": "Assets expected to be realized within twelve months.",
    "Non-Current Asset": "Assets held for long-term use beyond twelve months.",
    "Current Liability": "Obligations payable within twelve months.",
    "Non-Current Liability": "Obligations payable after twelve months.",
    "Expense": "Outflows or depletion of assets to generate revenue.",
    "Revenue": "Income generated from ordinary activities.",
}


class ScheduleRepository:
    """Data access for regulatory text corpus."""

    async def get_definition(self, category: str) -> str:
        return SCHEDULE_III_DEFINITIONS.get(
            category,
            "No regulatory definition available for this category.",
        )
