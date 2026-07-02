from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.tournament.domain.validate_tournament import Name, Organizer

class TournamentStatus(str, Enum):
    UPCOMING = "UPCOMING"
    SUSPENDED = "SUSPENDED"
    ONGOING = "ONGOING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"

@dataclass
class Tournament:
    """
    Entidad de dominio Tournament.
    No tiene dependencias de frameworks externos.
    """
    id: str
    name: str
    game: str
    organizer: str
    start_date: datetime
    end_date: datetime
    prize_pool: Decimal
    description: str | None = None
    status: TournamentStatus = TournamentStatus.UPCOMING
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self.name = Name(self.name).value
        self.organizer = Organizer(self.organizer).value

    def change_status_tournament(self, new_status: TournamentStatus):
        if (self.status == TournamentStatus.UPCOMING
            and new_status == TournamentStatus.COMPLETED):
            raise InvalidValueException("Un torneo upcoming no puede estar completed")

        if (self.status == TournamentStatus.SUSPENDED
            and new_status == TournamentStatus.COMPLETED):
            raise InvalidValueException("Un torneo suspended no puede estar completed")

        if (self.status == TournamentStatus.ONGOING
            and new_status == TournamentStatus.UPCOMING):
            raise InvalidValueException("Un torneo ongoing no puede estar upcoming")

        if (self.status == TournamentStatus.COMPLETED
            and new_status != TournamentStatus.UPCOMING):
            raise InvalidValueException("Un torneo completed solo puede cambiar a upcoming")

        if (self.status == TournamentStatus.CANCELLED
            and new_status != TournamentStatus.UPCOMING or new_status != TournamentStatus.ONGOING):
            raise InvalidValueException("Un torneo cancelled solo puede cambiar a upcoming")

        self.status = new_status

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
