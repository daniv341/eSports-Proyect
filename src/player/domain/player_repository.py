from abc import ABC, abstractmethod

from src.player.domain.player import Player


class PlayerRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, player: Player) -> Player:
        """Persiste un nuevo jugador."""
        ...

    @abstractmethod
    async def find_by_id(self, player_id: str) -> Player | None:
        """Busca un jugador por su ID."""
        ...

    @abstractmethod
    async def find_by_user_id(self, user_id: str) -> Player | None:
        """Busca un jugador por su ID."""
        ...

    @abstractmethod
    async def find_by_username(self, username: str) -> Player | None:
        """Busca un jugador por su username único."""
        ...


    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Player]:
        """Devuelve una lista paginada de jugadores."""
        ...

    @abstractmethod
    async def update(self, player: Player) -> Player:
        """Actualiza un jugador existente."""
        ...

    @abstractmethod
    async def delete(self, player_id: str) -> None:
        """Elimina un jugador por su ID."""
        ...
