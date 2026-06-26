from src.platform.domain.platform import Platform
from src.platform.domain.platform_repository import PlatformRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException

async def _to_platform_unicity(platform: Platform, platform_repository: PlatformRepository) -> None:
        # Verificar unicidad de console
        existing_title = await platform_repository.find_by_console(platform.console)
        if existing_title:
            raise EntityAlreadyExistsException("Platform", "console", platform.console)
        
        return None