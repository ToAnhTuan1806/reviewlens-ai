from typing import Annotated

from fastapi import APIRouter, Depends

from app.core.config import Settings, get_settings
from app.core.errors import AiServiceError
from app.schemas.models import ModelsStatusResponse, PredictRequest
from app.services.model_registry import ModelRegistry

router = APIRouter(tags=["AI Models"])


def get_model_registry(settings: Annotated[Settings, Depends(get_settings)]) -> ModelRegistry:
    return ModelRegistry(settings)


@router.get("/models/status", response_model=ModelsStatusResponse)
def get_models_status(
    registry: Annotated[ModelRegistry, Depends(get_model_registry)],
) -> ModelsStatusResponse:
    return registry.get_status()


@router.post("/predict")
def predict(
    _payload: PredictRequest,
    registry: Annotated[ModelRegistry, Depends(get_model_registry)],
) -> dict[str, object]:
    status = registry.get_status()
    if not status.models_ready:
        raise AiServiceError(
            code="MODEL_NOT_READY",
            message="No trained model artifacts are loaded. Prediction is unavailable.",
            status_code=503,
            details={"model_status": status.model_status},
        )
    raise AiServiceError(
        code="MODEL_NOT_READY",
        message="Inference handlers are implemented in feature phases.",
        status_code=503,
    )
