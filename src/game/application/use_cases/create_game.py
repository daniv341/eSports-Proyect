from ulid import ULID

from src.game.application.ports.game_dtos import CreateGameDTO, GameResponseDTO
from src.game.domain.game import Game
from src.game.domain.game_repository import GameRepository

from src.platform.domain.platform_repository import PlatformRepository

from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.game.application.servicies.game_validator import _to_game_validator, _to_game_unicity

class CreateGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository, platform_repository: PlatformRepository):
        self._repo = game_repository
        self._repo_platform = platform_repository

    # se encarga de ejecutar el dto para crear el juego y devuelve un dto de respuesta con los datos creados del juego o lanza un error si el juego ya existe, para ello comprueba que no haya un juego con el mismo titulo
    async def execute(self, dto: CreateGameDTO) -> GameResponseDTO:
        platform = await _to_game_validator(dto, self._repo_platform)

        await _to_game_unicity(dto, self._repo)

        # crea la entidad de dominio
        game = Game(
            id=str(ULID()),
            title=dto.title,
            genre=dto.genre,
            platform=dto.platform,
            release_date=dto.release_date,
            publisher=dto.publisher,
            developer=dto.developer,
            description=dto.description,
        )

        # guarda la entidad en el repositorio
        saved = await self._repo.save(game)

        # dto de respuesta despues de la creacion
        return GameResponseDTO(
            id=saved.id,
            title=saved.title,
            genre=saved.genre,
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            release_date=saved.release_date,
            publisher=saved.publisher,
            developer=saved.developer,
            status=saved.status,
            description=saved.description,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )