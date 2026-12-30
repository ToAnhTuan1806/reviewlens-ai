from datetime import UTC, datetime
from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.common.schemas import (
    BackendComponentStatus,
    DatabaseComponentStatus,
    SystemComponents,
    SystemStatusResponse,
)
from app.core.config import Settings, get_settings
from app.db.session import check_database_readiness, get_db
from app.integrations.ai_client import get_ai_service_client

router = APIRouter(prefix="/system", tags=["System"])


@router.get("/status", response_model=SystemStatusResponse)
def get_system_status(
    db: Annotated[Session, Depends(get_db)],
    settings: Annotated[Settings, Depends(get_settings)],
) -> SystemStatusResponse:
    db_ok, db_detail = check_database_readiness(db)
    ai_client = get_ai_service_client(settings)
    ai_status = ai_client.get_model_status()

    overall_status = "ok" if (db_ok and ai_status.status == "available") else "degraded"

    return SystemStatusResponse(
        project=settings.app_name,
        phase=settings.phase,
        status=overall_status,
        timestamp=datetime.now(UTC).isoformat(),
        components=SystemComponents(
            backend=BackendComponentStatus(status="up", version=settings.app_version),
            database=DatabaseComponentStatus(
                status="ready" if db_ok else "unavailable",
                detail=db_detail,
            ),
            ai_service=ai_status,
        ),
    )
