from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException

class GameStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DISCONTINUED = "DISCONTINUED"

class Platform(str, Enum):
    PC = "PC"
    PLAYSTATION = "PLAYSTATION"
    XBOX = "XBOX"
    MOBILE = "MOBILE"
    CROSS_PLATFORM = "CROSS_PLATFORM"

class Genres(str, Enum):
    ACTION = "ACTION"
    ADVENTURE = "ADVENTURE"
    RPG = "RPG"
    STRATEGY = "STRATEGY"
    SPORTS = "SPORTS"
    SIMULATION = "SIMULATION"

@dataclass
class Game:
    """
    Entidad de dominio Juego.
    No tiene dependencias de frameworks externos.
    """
    id: str
    title: str
    genre: Genres
    platform: Platform
    release_date: datetime
    publisher: str
    # aunque parezca una tontera, los atributos que tengan valores por defecto van despues, esto es una regla de python
    developer: str | None = None
    status: GameStatus = GameStatus.ACTIVE
    description: str | None = None
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self._validate()

    def _validate(self):
        if not self.title or len(self.title.strip()) < 2:
            raise InvalidValueException("El titulo del juego debe tener al menos 3 caracteres.")
        if not self.developer or len(self.developer.strip()) < 2:
            raise InvalidValueException("El desarollador del juego debe tener al menos 3 caracteres.")
        if not self.publisher or len(self.publisher.strip()) < 2:
            raise InvalidValueException("El editor del juego debe tener al menos 3 caracteres.")
        
# Comportamientos de Dominio

    # marca un juego como inactivo, nuevos jugadores no podran unirse pero los existentes pueden seguir usandolo
    def inactive(self) -> None:
        if self.status == GameStatus.DISCONTINUED:
            raise InvalidValueException("Un juego descontinuado no puede ser inactivado.")
        self.status = GameStatus.INACTIVE
        self._touch()

    # marca un juego como activo, los jugadores pueden unirse y jugarlo
    def activate(self) -> None:
        if self.status == GameStatus.INACTIVE:
            raise InvalidValueException("Un juego inactivo no puede ser activado directamente.")
        self.status = GameStatus.ACTIVE
        self._touch()

    # marca un juego como descontinuado, nuevos jugadores no podran unirse pero los existentes pueden seguir usandolo
    def discontinued(self) -> None:
        self.status = GameStatus.DISCONTINUED
        self._touch()

    @property
    # compureba que el juego este activo
    def is_active(self) -> bool:
        return self.status == GameStatus.ACTIVE

    #captura la ultima donde el juego fue juego
    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)