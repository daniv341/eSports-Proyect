from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.game.domain.validate_game import Title, Publisher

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
        self.title = Title(self.title).value
        self.publisher = Publisher(self.publisher).value  
        
# Comportamientos de Dominio

    # un juego descontinuado no puede ser inactivo
    def discontinued_changed_to_inactive(self, new_status: GameStatus):
        print("Estado actual:", self.status)
        print("Nuevo estado:", new_status)
        if (self.status == GameStatus.DISCONTINUED
            and new_status == GameStatus.INACTIVE):
            raise InvalidValueException("Un juego descontinuado no puede estar inactivo")

        self.status = new_status

    #captura la ultima donde el juego fue juego
    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)