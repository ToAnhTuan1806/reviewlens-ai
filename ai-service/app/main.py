from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.api.router import api_router
from app.core.config import Settings, get_settings
from app.core.errors import error_payload, register_exception_handlers
from app.core.logging import configure_logging
from app.schemas.models import HealthResponse
from app.services.model_registry import ModelRegistry


def create_app(settings: Settings | None = None) -> FastAPI:
    active_settings = settings or get_settings()
    configure_logging(active_settings.log_level)

    app = FastAPI(
        title=active_settings.app_name,
        version=active_settings.app_version,
        description=(
            "ReviewLens AI Inference Service Foundation (RL-BASE). "
            "Starts cleanly without trained model artifacts and never fabricates predictions."
        ),
    )

    register_exception_handlers(app)

    @app.get("/health", response_model=HealthResponse, tags=["Health"])
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            service="ai-service",
            service_state="SERVICE_UP",
            version=active_settings.app_version,
        )

    @app.get("/ready", tags=["Health"])
    def ready() -> JSONResponse:
        status = ModelRegistry(active_settings).get_status()
        if not status.models_ready:
            return JSONResponse(
                status_code=503,
                content={
                    **status.model_dump(),
                    **error_payload(
                        code="MODEL_NOT_READY",
                        message="Service is up, but trained models are not loaded.",
                    ),
                },
            )
        return JSONResponse(status_code=200, content=status.model_dump())

    app.include_router(api_router)
    return app


app = create_app()
