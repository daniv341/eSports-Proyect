from src.region.domain.region_repository import RegionRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

class DeleteRegionUseCase:
    def __init__(self, region_repository: RegionRepository):
        self._repo = region_repository

    async def execute_by_id(self, region_id: str) -> None:
        region = await self._repo.find_by_id(region_id)
        if not region:
            raise EntityNotFoundException("Region", region_id)

        await self._repo.delete_by_id(region_id)

    # elimina segun el nombre
    async def execute_by_country(self, country: str) -> None:
        region = await self._repo.find_by_country(country)
        if not region:
            raise EntityNotFoundException("Region", "country", country)

        # borra segun el id
        await self._repo.delete_by_country(region.country)