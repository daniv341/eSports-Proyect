from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional

from sqlalchemy import DECIMAL, Column, DateTime

from sqlmodel import SQLModel, Field

from src.tournament.domain.tournament import TournamentStatus

class TournamentModel(SQLModel, table=True):
    """
    Modelo de base de datos para Tournament.
    Pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "tournaments"

    id: str = Field(primary_key=True)
    name: str = Field(unique=True, index=True, max_length=50)
    game: str = Field(foreign_key="games.id", index=True)
    status: TournamentStatus
    description: Optional[str] = Field(max_length=500)
    organizer: str = Field(default=None, max_length=50)
    start_date: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    end_date: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    prize_pool: Decimal = Field(sa_type=DECIMAL(10, 2))
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
