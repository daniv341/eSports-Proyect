from abc import ABC, abstractmethod

from src.game.domain.game import Game

# se encarga de definir que se puede hacer con el objeto Game, es decir cual otro archivo que implemente este repositorio debera definir como se implementan las lases comprendidas en este archivo
class GameRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, game: Game) -> Game:
        """Persiste un nuevo juego."""
        ...
    
    @abstractmethod
    async def find_by_id(self, game_id: str) -> Game | None:
        """Busca un juego por su ID."""
        ...
    
    @abstractmethod
    async def find_by_title(self, title: str) -> Game | None:
        """Busca un juego por su título único."""
        ...
    
    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Game]:
        """Devuelve una lista paginada de juegos."""
        ...
    
    @abstractmethod
    async def update_by_id(self, game: Game) -> Game:
        """Actualiza un juego existente."""
        ...

    @abstractmethod
    async def update_by_title(self, game: Game) -> Game:
        """Actualiza un juego existente."""
        ...
    
    @abstractmethod
    async def delete_by_id(self, game_id: str) -> None:
        """Elimina un juego por su ID."""
        ...

    @abstractmethod
    async def delete_by_title(self, game_id: str) -> None:
        """Elimina un juego por su ID."""
        ...