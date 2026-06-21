from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import SQLModel, Field

from src.region.domain.region import RegionStatus, RegionType

class RegionModel(SQLModel, table=True):
    """
    modelo de la table base de datos para la Region.
    pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "regions"

    id: str = Field(primary_key=True)
    country: str = Field(unique=True, index=True, max_length=50)
    type: RegionType = Field(default=RegionType.NA)
    status: RegionStatus = Field(default=RegionStatus.ACTIVE)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )