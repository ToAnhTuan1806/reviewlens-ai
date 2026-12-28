from collections.abc import Generator
from functools import lru_cache

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.core.config import get_settings


@lru_cache
def get_engine() -> Engine:
    settings = get_settings()
    connect_args = (
        {"connect_timeout": 3} if settings.database_url.startswith("postgresql") else {}
    )
    return create_engine(
        settings.database_url,
        pool_pre_ping=True,
        connect_args=connect_args,
    )


def get_session_factory() -> sessionmaker[Session]:
    return sessionmaker(bind=get_engine(), autocommit=False, autoflush=False)


def get_db() -> Generator[Session, None, None]:
    db = get_session_factory()()
    try:
        yield db
    finally:
        db.close()


def check_database_readiness(db: Session) -> tuple[bool, str]:
    try:
        result = db.execute(text("SELECT 1")).scalar_one()
        if result == 1:
            return True, "SELECT 1 succeeded"
        return False, f"Unexpected SELECT 1 result: {result}"
    except Exception as exc:
        # Expose only exception type to avoid leaking credentials or connection URLs
        return False, f"Database unavailable ({type(exc).__name__})"
