"""Smoke tests confirming DVC and MLflow availability in mlops/.venv."""

import importlib.metadata


def test_dvc_and_mlflow_approved_versions_installed():
    assert importlib.metadata.version("dvc") == "3.68.0"
    assert importlib.metadata.version("mlflow") == "3.19.0"
