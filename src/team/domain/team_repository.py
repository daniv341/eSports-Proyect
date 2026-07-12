from abc import ABC, abstractmethod

from src.team.domain.team import Team


class TeamRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, team: Team) -> Team:
        """Persiste un nuevo team."""
        ...

    @abstractmethod
    async def find_by_id(self, team_id: str) -> Team | None:
        """Busca un team por su ID."""
        ...

    @abstractmethod
    async def find_by_name(self, team_id: str) -> Team | None:
        """Busca un team por su name."""
        ...

    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Team]:
        """Devuelve una lista paginada de teams."""
        ...

    @abstractmethod
    async def update(self, team: Team) -> Team:
        """Actualiza un team existente."""
        ...

    @abstractmethod
    async def delete(self, team_id: str) -> None:
        """Elimina un team por su ID."""
        ...
