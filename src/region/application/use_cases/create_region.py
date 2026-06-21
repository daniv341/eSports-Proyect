from ulid import ULID

from src.region.application.ports.region_dtos import CreateRegionDTO, RegionResponseDTO
from src.region.domain.region import Region
from src.region.domain.region_repository import RegionRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException

class CreateRegionUseCase:
    def __init__(self, region_repository: RegionRepository):
        self._repo = region_repository

    async def execute(self, dto: CreateRegionDTO) -> RegionResponseDTO:
        existing_region = await self._repo.find_by_country(dto.country)
        if existing_region:
            raise EntityAlreadyExistsException("Region", "country", dto.country)

        region = Region(
            id=str(ULID()),
            country=dto.country,
            type=dto.type,
            status=dto.status,
        )

        saved = await self._repo.save(region)

        return RegionResponseDTO(
            id=saved.id,
            country=saved.country,
            type=saved.type,
            status=saved.status,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )