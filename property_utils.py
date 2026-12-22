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


def compute_garage_to_living_ratio(garage_area: float, living_area: float) -> float:
    """Return garage area as a fraction of living area."""
    if living_area <= 0:
        raise ValueError("living_area must be positive.")
    return round(float(garage_area) / float(living_area), 4)


def describe_quality(overall_qual: int) -> str:
    """Map numeric OverallQual (1-10) to a human-readable tier."""
    qual = int(overall_qual)
    if qual <= 3:
        return "Basic"
    if qual <= 6:
        return "Average"
    if qual <= 8:
        return "Above Average"
    return "Luxury"


def compute_basement_to_living_ratio(bsmt_sf: float, living_area: float) -> float:
    """Return basement area as a fraction of living area."""
    if living_area <= 0:
        raise ValueError("living_area must be positive.")
    return round(float(bsmt_sf) / float(living_area), 4)


def classify_garage_capacity(garage_cars: int) -> str:
    """Classify garage capacity into a descriptive label."""
    cars = int(garage_cars)
    if cars <= 0:
        return "No Garage"
    if cars == 1:
        return "Single"
    if cars == 2:
        return "Double"
    return "Multi-Car"


def classify_living_area(gr_liv_area: float) -> str:
    """Classify above-grade living area into a size tier."""
    area = float(gr_liv_area)
    if area < 1200:
        return "Compact"
    if area < 2400:
        return "Standard"
    return "Spacious"


def summarize_property(features: dict) -> dict:
    """Return a high-level summary of property attributes."""
    return {
        "era": classify_era(features["YearBuilt"]),
        "age_years": compute_property_age(features["YearBuilt"]),
        "quality_tier": describe_quality(features["OverallQual"]),
        "size_tier": classify_living_area(features["GrLivArea"]),
        "garage_tier": classify_garage_capacity(features["GarageCars"]),
    }


def compute_total_area(gr_liv_area: float, total_bsmt_sf: float, garage_area: float) -> float:
    """Return combined living, basement, and garage square footage."""
    return round(float(gr_liv_area) + float(total_bsmt_sf) + float(garage_area), 2)


def has_basement(total_bsmt_sf: float) -> bool:
    """Return True if the property has a non-zero basement area."""
    return float(total_bsmt_sf) > 0.0


def is_modern_build(year_built: int, cutoff: int = 2000) -> bool:
    """Return True if the property was built on or after `cutoff`."""
    return int(year_built) >= int(cutoff)


def has_garage(garage_cars: int, garage_area: float) -> bool:
    """Return True if the property has a garage with capacity or area."""
    return int(garage_cars) > 0 and float(garage_area) > 0.0


def compute_living_to_total_ratio(
    gr_liv_area: float, total_bsmt_sf: float, garage_area: float
) -> float:
    """Return above-grade living area as a fraction of total area."""
    total = compute_total_area(gr_liv_area, total_bsmt_sf, garage_area)
    if total <= 0:
        raise ValueError("Total area must be positive.")
    return round(float(gr_liv_area) / total, 4)


def is_luxury_property(overall_qual: int, gr_liv_area: float) -> bool:
    """Return True if the property meets luxury quality and size thresholds."""
    return int(overall_qual) >= 8 and float(gr_liv_area) >= 2500.0


def compute_property_score(features: dict) -> float:
    """Compute a normalized 0-100 composite score from quality, area, and garage."""
    qual_score = (float(features["OverallQual"]) / 10.0) * 50.0
    area_score = min(1.0, float(features["GrLivArea"]) / 4000.0) * 35.0
    garage_score = min(1.0, float(features["GarageCars"]) / 3.0) * 15.0
    return round(qual_score + area_score + garage_score, 2)
