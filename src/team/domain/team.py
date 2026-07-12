from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.team.domain.validate_team import Name


class TeamStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    SUSPENDED = "SUSPENDED"
    BANNED = "BANNED"

@dataclass
class Team:
    """
    Entidad de dominio Team.
    No tiene dependencias de frameworks externos.
    """
    id: str
    name: str
    country: str
    tag: str | None = None
    logo_url: str| None = None
    status: TeamStatus = TeamStatus.ACTIVE
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self.name = Name(self.name).value

    def banned_changed_to_suspended(self, new_status: TeamStatus):
        if (self.status == TeamStatus.BANNED
            and new_status == TeamStatus.SUSPENDED):
            raise InvalidValueException("Un equipo baneado no puede ser suspendido.")

        self.status = new_status

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
