from abc import ABC, abstractmethod

from src.platform.domain.platform import Platform


class PlatformRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, platform: Platform) -> Platform:
        """Persiste un nuevo platform."""
        ...

    @abstractmethod
    async def find_by_id(self, platform_id: str) -> Platform | None:
        """Busca un platform por su ID."""
        ...

    @abstractmethod
    async def find_by_console(self, console: str) -> Platform | None:
        """Busca un platform por su console."""
        ...

    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Platform]:
        """Devuelve una lista paginada de platforms."""
        ...

    @abstractmethod
    async def update(self, platform: Platform) -> Platform:
        """Actualiza un platform existente."""
        ...

    @abstractmethod
    async def delete(self, platform_id: str) -> None:
        """Elimina un platform por su ID."""
        ...
