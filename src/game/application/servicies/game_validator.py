from src.game.domain.game import Game
from src.game.application.ports.game_dtos import GameResponseDTO
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, EntityAlreadyExistsException

from src.game.domain.game_repository import GameRepository
from src.platform.domain.platform_repository import PlatformRepository

from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.platform.domain.platform import Platform

async def _to_game_unicity(game: Game, game_repository: GameRepository) -> None:
        # Verificar unicidad de title
        existing_title = await game_repository.find_by_title(game.title)
        if existing_title:
            raise EntityAlreadyExistsException("Juego", "title", game.title)
        
        return None

async def _to_update_game_validator(game: Game, platform_repository: PlatformRepository) -> Platform | None: # aqui no es necesaria una tupla porque es solo 1
        platform = None

        platform = await platform_repository.find_by_id(game.platform)

        if not platform:
            raise EntityNotFoundException("Platform", game.platform)

        return platform

async def _to_game_validator(game: Game, platform_repository: PlatformRepository) -> Platform | None: # aqui no es necesaria una tupla porque es solo 1
        platform = await platform_repository.find_by_id(game.platform)

        if not platform:
            raise EntityNotFoundException("Platform", game.platform)

        return platform

async def _to_game_response(game: Game, platform_repository: PlatformRepository) -> tuple[Platform]:
        platform = await platform_repository.find_by_id(game.platform)
        if not platform:
            raise EntityNotFoundException("Platform", game.platform)
        
        return GameResponseDTO(
            id=game.id,
            title=game.title,
            genre=game.genre,
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            release_date=game.release_date,
            publisher=game.publisher,
            developer=game.developer,
            status=game.status,
            description=game.description,
            created_at=game.created_at,
            updated_at=game.updated_at,
        )