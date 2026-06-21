from src.platform.application.ports.platform_dtos import UpdatePlatformDTO, PlatformResponseDTO
from src.platform.domain.platform_repository import PlatformRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class UpdatePlatformUseCase:
    def __init__(self, platform_repository: PlatformRepository):
        self._repo = platform_repository

    async def execute(self, platform_id: str, dto: UpdatePlatformDTO) -> PlatformResponseDTO:
        platform = await self._repo.find_by_id(platform_id)
        if not platform:
            raise EntityNotFoundException("Platform", platform_id)

        if dto.status is not None:
            platform.status = dto.status
            
        platform._touch()
        updated = await self._repo.update(platform)

        return PlatformResponseDTO(
            id=updated.id,
            console=updated.console,
            status=updated.status,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
