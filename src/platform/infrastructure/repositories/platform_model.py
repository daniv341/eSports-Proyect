from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import SQLModel, Field

from src.platform.domain.platform import Console,PlatformStatus


class PlatformModel(SQLModel, table=True):
    """
    Modelo de base de datos para Platform.
    Pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "platforms"

    id: str = Field(primary_key=True)
    console: Console = Field(default=Console.PC)
    status: PlatformStatus = Field(default=PlatformStatus.ACTIVE)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
