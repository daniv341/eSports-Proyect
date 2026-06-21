from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException


class PlatformStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

class Console(str, Enum):
    PC = "PC"
    PLAYSTATION_5 = "PLAYSTATION_5"
    PLAYSTATION_4 = "PLAYSTATION_4"
    XBOX_1 = "XBOX_1"
    XBOX_SERIES_X = "XBOX_SERIES_X"
    MOBILE = "MOBILE"
    NINTENDO_SWITCH = "NINTENDO_SWITCH"
    CROSS_PLATFORM = "CROSS_PLATFORM"

@dataclass
class Platform:
    """
    Entidad de dominio Platform.
    No tiene dependencias de frameworks externos.
    """
    id: str
    console: Console = Console.PC
    status: PlatformStatus = PlatformStatus.ACTIVE
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

# Comportamiento de Dominio

    def activate(self) -> None:
        self.status = PlatformStatus.ACTIVE
        self._touch()

    def deactivate(self) -> None:
        self.status = PlatformStatus.INACTIVE
        self._touch()

    @property
    def is_active(self) -> bool:
        return self.status == PlatformStatus.ACTIVE
    
    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
