from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Shared SQLAlchemy DeclarativeBase. Business models are added in feature phases."""
