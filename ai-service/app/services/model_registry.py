from pathlib import Path

from app.core.config import Settings
from app.schemas.models import ModelSlotStatus, ModelsStatusResponse


def resolve_device(requested_device: str) -> str:
    if requested_device == "cpu":
        return "cpu"
    try:
        import torch

        cuda_ok = bool(torch.cuda.is_available())
    except ImportError:
        cuda_ok = False

    if requested_device == "cuda":
        return "cuda" if cuda_ok else "cpu"
    return "cuda" if cuda_ok else "cpu"


class ModelRegistry:
    """Tracks configured model artifact slots without fabricating readiness or predictions."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._loaded_models: dict[str, object] = {}

    def _inspect_slot(self, task: str, configured_path: str | None) -> ModelSlotStatus:
        cleaned = (configured_path or "").strip()
        configured = bool(cleaned)
        exists = bool(cleaned and Path(cleaned).exists())
        is_loaded = task in self._loaded_models and exists
        return ModelSlotStatus(
            task="sentiment" if task == "sentiment" else "topic",
            status="MODEL_READY" if is_loaded else "MODEL_NOT_LOADED",
            ready=is_loaded,
            artifact_configured=configured,
            artifact_exists=exists,
        )

    def get_status(self) -> ModelsStatusResponse:
        sentiment_slot = self._inspect_slot("sentiment", self.settings.sentiment_model_path)
        topic_slot = self._inspect_slot("topic", self.settings.topic_model_path)
        models_ready = sentiment_slot.ready and topic_slot.ready
        model_status = "MODEL_READY" if models_ready else "MODEL_NOT_LOADED"
        active_device = resolve_device(self.settings.ai_device)
        detail = (
            "All configured models are loaded and ready."
            if models_ready
            else "AI service is running without trained model artifacts; inference is unavailable."
        )
        return ModelsStatusResponse(
            service_state="SERVICE_UP",
            model_status=model_status,
            models_ready=models_ready,
            device=active_device,
            requested_device=self.settings.ai_device,
            detail=detail,
            models={
                "sentiment": sentiment_slot,
                "topic": topic_slot,
            },
        )
