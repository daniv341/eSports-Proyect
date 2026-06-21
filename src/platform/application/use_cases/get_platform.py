from src.platform.application.ports.platform_dtos import PlatformResponseDTO, PlatformListResponseDTO
from src.platform.domain.platform_repository import PlatformRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class GetPlatformUseCase:
    def __init__(self, platform_repository: PlatformRepository):
        self._repo = platform_repository

    async def execute_by_id(self, platform_id: str) -> PlatformResponseDTO:
        platform = await self._repo.find_by_id(platform_id)
        if not platform:
            raise EntityNotFoundException("Platform", platform_id)

        return PlatformResponseDTO(
            id=platform.id,
            console=platform.console,
            status=platform.status,
            created_at=platform.created_at,
            updated_at=platform.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> PlatformListResponseDTO:
        platforms = await self._repo.find_all(skip=skip, limit=limit)

        platform_dtos = [
            PlatformResponseDTO(
                id=p.id,
                console=p.console,
                status=p.status,
                created_at=p.created_at,
                updated_at=p.updated_at,
            )
            for p in platforms
        ]

        return PlatformListResponseDTO(
            platforms=platform_dtos,
            total=len(platform_dtos),
            skip=skip,
            limit=limit,
        )
