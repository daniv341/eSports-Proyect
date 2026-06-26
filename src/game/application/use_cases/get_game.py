from src.game.application.ports.game_dtos import GameResponseDTO, GameListResponseDTO
from src.game.domain.game_repository import GameRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.platform.domain.platform_repository import PlatformRepository

from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.game.application.servicies.game_validator import _to_game_validator, _to_game_response

class GetGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository, platform_repository: PlatformRepository):
        self._repo = game_repository
        self._repo_platform = platform_repository

    # se encarga de buscar el juego por el id, si no lo encuentra lanza un error, si lo encuentra devuelve un dto con los datos del juego
    async def execute_by_id(self, game_id: str) -> GameResponseDTO:
        # busca el id del juego
        game = await self._repo.find_by_id(game_id)
        # si no existe lanza un error
        if not game:
            raise EntityNotFoundException("Juego", game_id)
        
        platform = await _to_game_validator(game, self._repo_platform)

        # dto de respuesta despues de la busqueda por id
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
    

    async def execute_by_title(self, game_id: str) -> GameResponseDTO:
        # busca el id del juego
        game = await self._repo.find_by_title(game_id)
        # si no existe lanza un error
        if not game:
            raise EntityNotFoundException("Juego", game_id)
        
        platform = await _to_game_validator(game, self._repo_platform)

        # dto de respuesta despues de la busqueda por id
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
    

    async def execute_all(self, skip: int = 0, limit: int = 20) -> GameListResponseDTO:
        games = await self._repo.find_all(skip=skip, limit=limit)

        game_dtos = [
            await _to_game_response(g, self._repo_platform)
            for g in games
        ]

        return GameListResponseDTO(
            games=game_dtos, 
            total=len(game_dtos),
            skip=skip,
            limit=limit,
        )
    