from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, String, ForeignKey

from sqlmodel import SQLModel, Field


class TeamRosterPlayerModel(SQLModel, table=True):
    """
    Modelo de base de datos para TeamRosterPlayer.
    Pertenece a la capa de infraestructura, es una tabla intermedia.
    """
    __tablename__ = "team_roster_players"

    team_roster_id: str = Field(
        sa_column=Column(String, ForeignKey("team_rosters.id", ondelete="CASCADE"), primary_key=True, index=True)
    )

    player_id: str = Field(
        sa_column=Column(String, ForeignKey("players.id", ondelete="CASCADE"),
        primary_key=True, index=True)
    )