from abc import ABC, abstractmethod

from src.tournament.domain.tournament import Tournament


class TournamentRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, tournament: Tournament) -> Tournament:
        """Persiste un nuevo tournament."""
        ...

    @abstractmethod
    async def find_by_id(self, tournament_id: str) -> Tournament | None:
        """Busca un tournament por su ID."""
        ...

    @abstractmethod
    async def find_by_name(self, tournament_name: str) -> Tournament | None:
        """Busca un tournament por su name."""
        ...

    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Tournament]:
        """Devuelve una lista paginada de tournaments."""
        ...

    @abstractmethod
    async def update(self, tournament: Tournament) -> Tournament:
        """Actualiza un tournament existente."""
        ...

    @abstractmethod
    async def delete(self, tournament_id: str) -> None:
        """Elimina un tournament por su ID."""
        ...
