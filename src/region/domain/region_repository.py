from abc import ABC, abstractmethod

from src.region.domain.region import Region

class RegionRepository(ABC):
    """
    Puerto de salida (driven port).
    Define el contrato que cualquier implementación de repositorio debe cumplir.
    """

    @abstractmethod
    async def save(self, region: Region) -> Region:
        """Persiste una nueva region."""
        ...
    
    @abstractmethod
    async def find_by_id(self, region_id: str) -> Region | None:
        """Busca una region por su ID."""
        ...
    
    @abstractmethod
    async def find_by_country(self, country: str) -> Region | None:
        """Busca una region por su nombre de pais unico."""
        ...
    
    @abstractmethod
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Region]:
        """Devuelve una lista paginada de regiones."""
        ...
    
    @abstractmethod
    async def update_by_id(self, region_id: str) -> Region:
        """Actualiza una region existente por su ID."""
        ...
    
    @abstractmethod
    async def update_by_country(self, country: str) -> Region:
        """Actualiza una region existente por su nombre de pais unico."""
        ...

    @abstractmethod
    async def delete_by_id(self, region_id: str) -> None:
        """Elimina una region por su ID."""
        ...

    @abstractmethod
    async def delete_by_country(self, country: str) -> None:
        """Elimina una region por su nombre de pais unico."""
        ...