from typing import Literal

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: Literal["ok"]
    service: str
    version: str


class ReadinessResponse(BaseModel):
    status: Literal["ready"]
    database: Literal["ready"]
    detail: str


class BackendComponentStatus(BaseModel):
    status: Literal["up", "down"]
    version: str


class DatabaseComponentStatus(BaseModel):
    status: Literal["ready", "unavailable"]
    detail: str


class AiServiceComponentStatus(BaseModel):
    status: Literal["available", "unavailable"]
    service_state: Literal["SERVICE_UP", "SERVICE_UNAVAILABLE"]
    model_status: Literal["MODEL_NOT_LOADED", "MODEL_READY", "UNKNOWN"]
    device: str
    detail: str


class SystemComponents(BaseModel):
    backend: BackendComponentStatus
    database: DatabaseComponentStatus
    ai_service: AiServiceComponentStatus


class SystemStatusResponse(BaseModel):
    project: str
    phase: str
    status: Literal["ok", "degraded"]
    timestamp: str
    components: SystemComponents
