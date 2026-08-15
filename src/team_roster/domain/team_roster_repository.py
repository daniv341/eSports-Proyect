from abc import ABC, abstractmethod

from src.team_roster.domain.team_roster import TeamRoster


class TeamRosterRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, team_roster: TeamRoster) -> TeamRoster:
        """Persiste un nuevo team_roster."""
        ...

    @abstractmethod
    async def find_by_id(self, team_roster_id: str) -> TeamRoster | None:
        """Busca un team_roster por su ID."""
        ...

    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[TeamRoster]:
        """Devuelve una lista paginada de team_rosters."""
        ...

    @abstractmethod
    async def update(self, team_roster: TeamRoster) -> TeamRoster:
        """Actualiza un team_roster existente."""
        ...

    @abstractmethod
    async def delete(self, team_roster_id: str) -> None:
        """Elimina un team_roster por su ID."""
        ...
