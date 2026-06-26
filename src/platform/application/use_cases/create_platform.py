from ulid import ULID

from src.platform.application.ports.platform_dtos import CreatePlatformDTO, PlatformResponseDTO
from src.platform.domain.platform import Platform
from src.platform.domain.platform_repository import PlatformRepository

from src.platform.application.servicies.platform_validator import _to_platform_unicity

class CreatePlatformUseCase:
    def __init__(self, platform_repository: PlatformRepository):
        self._repo = platform_repository

    async def execute(self, dto: CreatePlatformDTO) -> PlatformResponseDTO:
        await _to_platform_unicity(dto, self._repo)
        
        platform = Platform(
            id=str(ULID()),
            console=dto.console,
            status=dto.status,
        )

        saved = await self._repo.save(platform)

        return PlatformResponseDTO(
            id=saved.id,
            console=saved.console,
            status=saved.status,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
