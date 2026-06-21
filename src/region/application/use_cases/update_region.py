from src.region.application.ports.region_dtos import UpdateRegionDTO, RegionResponseDTO
from src.region.domain.region_repository import RegionRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

class UpdateRegionUseCase:
    def __init__(self, region_repository: RegionRepository):
        self._repo = region_repository

    async def execute_by_id(self, region_id: str, dto: UpdateRegionDTO) -> RegionResponseDTO:
        region = await self._repo.find_by_id(region_id)
        if not region:
            raise EntityNotFoundException("Region", region_id)

        if dto.status is not None:
            region.status = dto.status

        region._touch()

        updated = await self._repo.update_by_id(region)

        return RegionResponseDTO(
            id=updated.id,
            country=updated.country,
            type=updated.type,
            status=updated.status,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
    
    # actualiza segun el nombre
    async def execute_by_country(self, country: str, dto: UpdateRegionDTO) -> RegionResponseDTO:
        region = await self._repo.find_by_country(country)
        if not region:
            raise EntityNotFoundException("Region", "country", country)

        if dto.status is not None:
            region.status = dto.status

        region._touch()

        updated = await self._repo.update_by_country(region)

        return RegionResponseDTO(
            id=updated.id,
            country=updated.country,
            type=updated.type,
            status=updated.status,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
    