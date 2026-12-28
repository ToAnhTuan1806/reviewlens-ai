"""Shared ML foundation unit tests using synthetic TEST ONLY inputs."""

import pytest

from src.common.contracts import ExperimentMetadata, ModelArtifactMetadata
from src.common.labels import LABEL_TO_ID, PROPOSED_SENTIMENT_LABELS, normalize_sentiment_label
from src.evaluation.metrics import compute_classification_metrics
from src.preprocessing.text_cleaner import normalize_whitespace


def test_proposed_sentiment_label_mapping():
    assert PROPOSED_SENTIMENT_LABELS == ("negative", "neutral", "positive")
    assert normalize_sentiment_label(" Positive ") == "positive"
    with pytest.raises(ValueError):
        normalize_sentiment_label("unknown_label")


def test_normalize_whitespace():
    assert normalize_whitespace("  TEST ONLY   san pham   tot  ") == "TEST ONLY san pham tot"


def test_compute_classification_metrics_on_synthetic_test_only_data():
    # TEST ONLY synthetic labels (not real benchmark results)
    y_true = ["negative", "neutral", "positive", "positive"]
    y_pred = ["negative", "neutral", "positive", "neutral"]
    result = compute_classification_metrics(
        y_true=y_true,
        y_pred=y_pred,
        labels=list(PROPOSED_SENTIMENT_LABELS),
    )
    assert result["accuracy"] == pytest.approx(0.75)
    for key in ("precision_macro", "recall_macro", "macro_f1", "weighted_f1", "confusion_matrix"):
        assert key in result
    assert len(result["confusion_matrix"]) == 3


def test_metadata_contracts_serialize_cleanly():
    artifact = ModelArtifactMetadata(
        model_name="test_only_placeholder",
        model_version="0.0.0-test",
        task="sentiment",
        framework="sklearn",
        dataset_version="test-only",
        split_id="split-test",
        random_seed=42,
        label_mapping=dict(LABEL_TO_ID),
    )
    exp = ExperimentMetadata(
        experiment_name="test-only-exp",
        model_name=artifact.model_name,
        model_version=artifact.model_version,
        dataset_version=artifact.dataset_version,
        split_id=artifact.split_id,
        random_seed=42,
        training_config={"seed": 42},
        runtime_metadata={"device": "cpu"},
        metrics={"macro_f1": 0.0},
    )
    assert artifact.to_dict()["task"] == "sentiment"
    assert exp.to_dict()["random_seed"] == 42
