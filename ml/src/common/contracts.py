"""Shared interfaces for datasets, model artifacts, and experiment metadata."""

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class DatasetRecordSpec:
    """Minimum expected schema for a processed review record."""

    review_id: str
    review_text: str
    sentiment_label: str | None = None
    topic_label: str | None = None
    rating: int | None = None
    source: str | None = None


@dataclass(frozen=True)
class ModelArtifactMetadata:
    """Metadata stored alongside any exported model artifact in ml/models/."""

    model_name: str
    model_version: str
    task: str  # "sentiment" | "topic"
    framework: str  # "sklearn" | "xgboost" | "transformers"
    dataset_version: str
    split_id: str
    random_seed: int
    label_mapping: dict[str, int]
    artifact_files: list[str] = field(default_factory=list)
    created_at_utc: str = ""

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class ExperimentMetadata:
    """Standard experiment metadata required for CLO1 & CLO2 benchmark reproducibility."""

    experiment_name: str
    model_name: str
    model_version: str
    dataset_version: str
    split_id: str
    random_seed: int
    training_config: dict[str, Any]
    runtime_metadata: dict[str, Any]
    metrics: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
