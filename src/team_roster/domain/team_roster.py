from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException, EntityNotFoundException, DomainException

@dataclass
class TeamRoster:
    """
    Entidad de dominio TeamRoster.
    No tiene dependencias de frameworks externos.
    """
    id: str
    team: str
    captain: str | None
    players: list[str]
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))


    def add_player(self, player: str):
        if player in self.players:
            raise InvalidValueException("Player ya ha sido añadido al roster")
        
        if len(self.players) >= 7:
            raise DomainException("No puede superar el limite de Players")
        
        self.players.append(player)

    def remove_player(self, player: str):
        if player not in self.players:
            raise EntityNotFoundException("Player", player)

        if self.captain == player:
            raise InvalidValueException("Captain no puede ser removido")

        self.players.remove(player)

    def set_captain(self, player: str):
        if player not in self.players:
            raise InvalidValueException("el captain elegido no esta en el roster")
        self.captain = player

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)
