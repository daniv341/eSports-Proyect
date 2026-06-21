from src.region.application.ports.region_dtos import RegionResponseDTO, RegionListResponseDTO
from src.region.domain.region_repository import RegionRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

class GetRegionUseCase:
    def __init__(self, region_repository: RegionRepository):
        self._repo = region_repository

    async def execute_by_id(self, region_id: str) -> RegionResponseDTO:
        region = await self._repo.find_by_id(region_id)
        if not region:
            raise EntityNotFoundException("Region", region_id)

        return RegionResponseDTO(
            id=region.id,
            country=region.country,
            type=region.type,
            status=region.status,
            created_at=region.created_at,
            updated_at=region.updated_at,
        )
    
    async def execute_by_country(self, country: str) -> RegionResponseDTO:
        region = await self._repo.find_by_country(country)
        if not region:
            raise EntityNotFoundException("Region", country)

        return RegionResponseDTO(
            id=region.id,
            country=region.country,
            type=region.type,
            status=region.status,
            created_at=region.created_at,
            updated_at=region.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> RegionListResponseDTO:
        regions = await self._repo.find_all(skip=skip, limit=limit)

        region_dtos = [
            RegionResponseDTO(
                id=r.id,
                country=r.country,
                type=r.type,
                status=r.status,
                created_at=r.created_at,
                updated_at=r.updated_at,
            )
            for r in regions
        ]

        return RegionListResponseDTO(
            regions=region_dtos, 
            total=len(region_dtos),
            skip=skip,
            limit=limit,
        )