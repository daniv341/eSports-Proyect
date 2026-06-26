from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import SQLModel, Field

from src.player.domain.player import PlayerStatus


class PlayerModel(SQLModel, table=True):
    """
    Modelo de base de datos para el Jugador.
    Pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    __tablename__ = "players"

    id: str = Field(primary_key=True)
    user_id: str = Field(foreign_key="users.id", unique=True, index=True)
    username: str = Field(unique=True, index=True, max_length=30)
    full_name: str = Field(max_length=100)
    country: str = Field(foreign_key="regions.id", index=True)
    date_of_birth: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    game: str = Field(foreign_key="games.id", index=True)
    platform: str = Field(foreign_key="platforms.id", index=True)
    status: PlayerStatus = Field(default=PlayerStatus.ACTIVE)
    bio: Optional[str] = Field(default=None, max_length=500)
    avatar_url: Optional[str] = Field(default=None, max_length=255)
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
