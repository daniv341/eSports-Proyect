from ulid import ULID

from src.game.application.ports.game_dtos import CreateGameDTO, GameResponseDTO
from src.game.domain.game import Game
from src.game.domain.game_repository import GameRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException

class CreateGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository):
        self._repo = game_repository

    # se encarga de ejecutar el dto para crear el juego y devuelve un dto de respuesta con los datos creados del juego o lanza un error si el juego ya existe, para ello comprueba que no haya un juego con el mismo titulo
    async def execute(self, dto: CreateGameDTO) -> GameResponseDTO:
        # verifica unicidad
        existing_game = await self._repo.find_by_title(dto.title)
        if existing_game:
            raise EntityAlreadyExistsException("Juego", "title", dto.title)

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
            platform=saved.platform,
            release_date=saved.release_date,
            publisher=saved.publisher,
            developer=saved.developer,
            status=saved.status,
            description=saved.description,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )