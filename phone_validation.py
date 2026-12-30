"""Input checks shared by the notebook and its unit tests."""

import math
from collections.abc import Mapping


CONDITION_SCORES = {"Poor": 0, "Fair": 1, "Good": 2, "Like New": 3}
PHONE_FIELDS = (
    "brand",
    "segment",
    "processor",
    "ram_gb",
    "storage_gb",
    "age_years",
    "battery_health_pct",
    "condition",
    "accessories_included",
)
CATEGORY_FIELDS = ("brand", "segment", "processor")
NUMERIC_FIELDS = ("ram_gb", "storage_gb", "age_years", "battery_health_pct")


def is_valid_resale_price(value, maximum=250_000):
    """Return whether a resale price is finite and within the project limits."""
    if isinstance(value, bool):
        return False
    try:
        price = float(value)
    except (TypeError, ValueError):
        return False
    return math.isfinite(price) and 0 < price <= maximum


def validate_phone(phone, known_categories):
    """Normalize and validate a phone record before model inference."""
    if not isinstance(phone, Mapping):
        raise ValueError("Phone input must be a mapping of feature names to values.")

    missing = [field for field in PHONE_FIELDS if field not in phone]
    if missing:
        raise ValueError(f"Missing phone fields: {', '.join(missing)}")

    normalized = dict(phone)
    condition = str(normalized["condition"]).strip().title()
    if condition not in CONDITION_SCORES:
        raise ValueError(f"Unsupported condition: {normalized['condition']!r}")
    normalized["condition"] = condition

    accessories = str(normalized["accessories_included"]).strip().title()
    if accessories not in {"Yes", "No"}:
        raise ValueError("accessories_included must be 'Yes' or 'No'.")
    normalized["accessories_included"] = accessories

    for field in CATEGORY_FIELDS:
        allowed = known_categories.get(field)
        if not allowed or normalized[field] not in allowed:
            raise ValueError(f"Unsupported {field}: {normalized[field]!r}")

    for field in NUMERIC_FIELDS:
        value = normalized[field]
        if isinstance(value, bool):
            raise ValueError(f"{field} must be a finite number.")
        try:
            number = float(value)
        except (TypeError, ValueError):
            raise ValueError(f"{field} must be a finite number.") from None
        if not math.isfinite(number):
            raise ValueError(f"{field} must be a finite number.")
        if field in {"ram_gb", "storage_gb"} and number <= 0:
            raise ValueError(f"{field} must be greater than zero.")
        if field == "age_years" and number < 0:
            raise ValueError("age_years cannot be negative.")
        if field == "battery_health_pct" and not 0 <= number <= 100:
            raise ValueError("battery_health_pct must be between 0 and 100.")
        normalized[field] = number

    return normalized
