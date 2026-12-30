from dataclasses import dataclass
from pathlib import Path
from typing import Literal, Protocol

ModelState = Literal["MODEL_NOT_LOADED", "MODEL_READY"]


@dataclass(frozen=True)
class ModelConfig:
    task: Literal["sentiment", "topic"]
    artifact_path: Path | None = None
    model_version: str | None = None


class BasePredictor(Protocol):
    def is_ready(self) -> bool: ...
    def predict(self, text: str) -> dict[str, object]: ...
