from typing import Literal

from pydantic import BaseModel, Field

ServiceState = Literal["SERVICE_UP"]
ModelState = Literal["MODEL_NOT_LOADED", "MODEL_READY"]


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    service_state: ServiceState
    version: str


class ModelSlotStatus(BaseModel):
    task: Literal["sentiment", "topic"]
    status: ModelState
    ready: bool
    artifact_configured: bool
    artifact_exists: bool


class ModelsStatusResponse(BaseModel):
    service_state: ServiceState
    model_status: ModelState
    models_ready: bool
    device: str
    requested_device: str
    detail: str
    models: dict[str, ModelSlotStatus]


class PredictRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
