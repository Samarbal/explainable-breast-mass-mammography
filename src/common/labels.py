"""Pathology label mapping used across the project."""

PATHOLOGY_MAP = {
    "BENIGN": "benign",
    "BENIGN_WITHOUT_CALLBACK": "benign",
    "MALIGNANT": "malignant",
}


def map_pathology(raw: str) -> str:
    """Map an official CBIS-DDSM pathology string to benign or malignant."""
    key = str(raw).strip().upper()
    try:
        return PATHOLOGY_MAP[key]
    except KeyError as exc:
        raise ValueError(f"Unknown pathology value: {raw!r}") from exc
