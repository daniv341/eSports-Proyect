from datetime import datetime, timezone
from typing import Optional

from sqlalchemy import Column, DateTime

from sqlmodel import SQLModel, Field

from src.game.domain.game import GameStatus, Genres

class GameModel(SQLModel, table=True):
    """
    modelo de la table base de datos para el Juego.
    pertenece a la capa de infraestructura, separado de la entidad de dominio.
    """
    # nombre de la tabla de base de datos
    __tablename__ = "games"

    # campos de la tabla, con sus tipos y restricciones
    # primary_key es la clave primaria
    # unique es un indice unico
    # index es un indice normal
    # max_length es la longitud maxima del campo
    # nullable es si el campo puede ser nulo o no
    # timezone es si el campo tiene zona horaria o no
    # Optional es si el campo es opcional o no, default es el valor por defecto del campo
    id: str = Field(primary_key=True)
    title: str = Field(unique=True, index=True, max_length=50)
    genre: Genres
    platform: str = Field(foreign_key="platforms.id", index=True)
    release_date: datetime = Field(
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    publisher: str = Field(max_length=30)
    developer: Optional[str] = Field(default=None, max_length=50)
    status: GameStatus = Field(default=GameStatus.ACTIVE)
    description: Optional[str] = Field(default=None, max_length=500)
    # default_factory genera el valor por defecto del campo, en este caso la fecha, que sera la del momento ya siendo si se crea o se actualiza
    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(DateTime(timezone=True), nullable=False)
    )
