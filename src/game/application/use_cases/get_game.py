from src.game.application.ports.game_dtos import GameResponseDTO, GameListResponseDTO
from src.game.domain.game_repository import GameRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

class GetGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository):
        self._repo = game_repository

    # se encarga de buscar el juego por el id, si no lo encuentra lanza un error, si lo encuentra devuelve un dto con los datos del juego
    async def execute_by_id(self, game_id: str) -> GameResponseDTO:
        # busca el id del juego
        game = await self._repo.find_by_id(game_id)
        # si no existe lanza un error
        if not game:
            raise EntityNotFoundException("Juego", game_id)

        # dto de respuesta despues de la busqueda por id
        return GameResponseDTO(
            id=game.id,
            title=game.title,
            genre=game.genre,
            platform=game.platform,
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

        # dto de respuesta despues de la busqueda por id
        return GameResponseDTO(
            id=game.id,
            title=game.title,
            genre=game.genre,
            platform=game.platform,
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
            GameResponseDTO(
                id=g.id,
                title=g.title,
                genre=g.genre,
                platform=g.platform,
                release_date=g.release_date,
                publisher=g.publisher,
                developer=g.developer,
                status=g.status,
                description=g.description,
                created_at=g.created_at,
                updated_at=g.updated_at,
            )
            for g in games
        ]

        return GameListResponseDTO(
            games=game_dtos, 
            total=len(game_dtos),
            skip=skip,
            limit=limit,
        )
    