from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException


class PlayerStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    SUSPENDED = "SUSPENDED"
    BANNED = "BANNED"


class GamePlatform(str, Enum):
    PC = "PC"
    PLAYSTATION = "PLAYSTATION"
    XBOX = "XBOX"
    MOBILE = "MOBILE"
    CROSS_PLATFORM = "CROSS_PLATFORM"


@dataclass
class Player:
    """
    Entidad de dominio Jugador.
    No tiene dependencias de frameworks externos.
    """
    id: str
    username: str
    email: str
    full_name: str
    country: str
    date_of_birth: datetime
    main_game: str
    platform: GamePlatform
    status: PlayerStatus = PlayerStatus.ACTIVE
    bio: str | None = None
    avatar_url: str | None = None
    total_wins: int = 0
    total_losses: int = 0
    total_earnings: float = 0.0
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self._validate()

    def _validate(self):
        if not self.username or len(self.username.strip()) < 3:
            raise InvalidValueException("El username debe tener al menos 3 caracteres.")
        if len(self.username) > 30:
            raise InvalidValueException("El username no puede superar 30 caracteres.")
        if "@" not in self.email:
            raise InvalidValueException("El email no tiene un formato válido.")
        if not self.full_name or len(self.full_name.strip()) < 2:
            raise InvalidValueException("El nombre completo debe tener al menos 2 caracteres.")
        if not self.main_game or len(self.main_game.strip()) == 0:
            raise InvalidValueException("El juego principal no puede estar vacío.")
        if self.total_wins < 0 or self.total_losses < 0:
            raise InvalidValueException("Las victorias y derrotas no pueden ser negativas.")
        if self.total_earnings < 0:
            raise InvalidValueException("Las ganancias totales no pueden ser negativas.")

    # --- Comportamientos de dominio ---

    def win_match(self) -> None:
        """Registra una victoria para el jugador."""
        self.total_wins += 1
        self._touch()

    def lose_match(self) -> None:
        """Registra una derrota para el jugador."""
        self.total_losses += 1
        self._touch()

    def add_earnings(self, amount: float) -> None:
        """Suma ganancias de premio al jugador."""
        if amount <= 0:
            raise InvalidValueException("El monto de ganancias debe ser positivo.")
        self.total_earnings += amount
        self._touch()

    def suspend(self) -> None:
        if self.status == PlayerStatus.BANNED:
            raise InvalidValueException("Un jugador baneado no puede ser suspendido.")
        self.status = PlayerStatus.SUSPENDED
        self._touch()

    def activate(self) -> None:
        if self.status == PlayerStatus.BANNED:
            raise InvalidValueException("Un jugador baneado no puede ser activado directamente.")
        self.status = PlayerStatus.ACTIVE
        self._touch()

    def ban(self) -> None:
        self.status = PlayerStatus.BANNED
        self._touch()

    @property
    def win_rate(self) -> float:
        """Calcula el porcentaje de victorias."""
        total = self.total_wins + self.total_losses
        if total == 0:
            return 0.0
        return round((self.total_wins / total) * 100, 2)

    @property
    def is_active(self) -> bool:
        return self.status == PlayerStatus.ACTIVE

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
