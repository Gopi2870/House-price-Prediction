"""Property age and architectural era classification helpers."""


def compute_property_age(year_built: int, current_year: int = 2026) -> int:
    """Return non-negative property age in years."""
    return max(0, int(current_year) - int(year_built))


def classify_era(year_built: int) -> str:
    """Classify a property into an architectural era based on YearBuilt."""
    year = int(year_built)
    if year < 1945:
        return "Historic"
    if year < 1980:
        return "Mid-Century"
    if year < 2005:
        return "Modern Classic"
    return "Contemporary"
