from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.api.router import api_router
from app.common.schemas import HealthResponse, ReadinessResponse
from app.core.config import Settings, get_settings
from app.core.errors import AppError, register_exception_handlers
from app.core.logging import configure_logging
from app.db.session import check_database_readiness, get_db


def create_app(settings: Settings | None = None) -> FastAPI:
    active_settings = settings or get_settings()
    configure_logging(active_settings.log_level)

    app = FastAPI(
        title=f"{active_settings.app_name} Backend API",
        version=active_settings.app_version,
        description=(
            "ReviewLens AI Backend Foundation (RL-BASE). "
            "Business endpoints are implemented in feature phases."
        ),
    )

    if active_settings.cors_origins_list:
        app.add_middleware(
            CORSMiddleware,
            allow_origins=active_settings.cors_origins_list,
            allow_credentials=False,
            allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
            allow_headers=["*"],
        )

    register_exception_handlers(app)

    @app.get("/health", response_model=HealthResponse, tags=["Health"])
    def health() -> HealthResponse:
        return HealthResponse(
            status="ok",
            service="backend",
            version=active_settings.app_version,
        )

    @app.get("/ready", response_model=ReadinessResponse, tags=["Health"])
    def ready(db: Annotated[Session, Depends(get_db)]) -> ReadinessResponse:
        ok, detail = check_database_readiness(db)
        if not ok:
            raise AppError(
                code="DATABASE_UNAVAILABLE",
                message=detail,
                status_code=503,
            )
        return ReadinessResponse(status="ready", database="ready", detail=detail)

    app.include_router(api_router)
    return app


app = create_app()
