from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import Relationship, SQLModel, Field

from src.player.infrastructure.repositories.player_model import PlayerModel
from src.team_roster.infrastructure.repositories.team_roster_player_model import TeamRosterPlayerModel


class TeamRosterModel(SQLModel, table=True):
    """
    Modelo de base de datos para TeamRoster.
    Pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "team_rosters"

    id: str = Field(primary_key=True)
    team: str = Field(foreign_key="teams.id", index=True)
    captain: Optional[str] = Field(default=None, foreign_key="players.id", index=True)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
