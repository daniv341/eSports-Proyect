from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.player.domain.validate_player import Username, FullName, MainGame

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
    user_id: str
    username: str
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
        self.username = Username(self.username).value
        self.full_name = FullName(self.full_name).value
        self.main_game = MainGame(self.main_game).value

    def banned_changed_to_suspended(self, new_status: PlayerStatus):
        print("Estado actual:", self.status)
        print("Nuevo estado:", new_status)
        if (self.status == PlayerStatus.BANNED
            and new_status == PlayerStatus.SUSPENDED):
            raise InvalidValueException("Un jugador baneado no puede ser suspendido.")

        self.status = new_status

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
