from src.platform.domain.platform_repository import PlatformRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class DeletePlatformUseCase:
    def __init__(self, platform_repository: PlatformRepository):
        self._repo = platform_repository

    async def execute(self, platform_id: str) -> None:
        platform = await self._repo.find_by_id(platform_id)
        if not platform:
            raise EntityNotFoundException("Platform", platform_id)

        await self._repo.delete(platform_id)
