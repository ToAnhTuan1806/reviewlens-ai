"""Proposed sentiment label mapping and taxonomy notes.

IMPORTANT: Final sentiment label mapping and topic taxonomy must be reviewed
and approved by all four team members before running real experiments.
"""

from typing import Final

PROPOSED_SENTIMENT_LABELS: Final[tuple[str, ...]] = ("negative", "neutral", "positive")

LABEL_TO_ID: Final[dict[str, int]] = {
    label: idx for idx, label in enumerate(PROPOSED_SENTIMENT_LABELS)
}
ID_TO_LABEL: Final[dict[int, str]] = {
    idx: label for idx, label in enumerate(PROPOSED_SENTIMENT_LABELS)
}


def normalize_sentiment_label(raw_label: str) -> str:
    cleaned = raw_label.strip().lower()
    if cleaned not in LABEL_TO_ID:
        raise ValueError(
            f"Unsupported sentiment label '{raw_label}'. "
            f"Expected one of {PROPOSED_SENTIMENT_LABELS}."
        )
    return cleaned
