from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import SQLModel, Field

from src.team.domain.team import TeamStatus


class TeamModel(SQLModel, table=True):
    """
    Modelo de base de datos para Team.
    Pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "teams"

    id: str = Field(primary_key=True)
    name: str = Field(max_length=30, index=True)
    country: str = Field(foreign_key="regions.id", index=True)
    tag: Optional[str] = Field(default=None, max_length=50)
    logo_url: Optional[str] = Field(default=None, max_length=255)
    status: TeamStatus = Field(default=TeamStatus.ACTIVE)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
