from src.game.application.ports.game_dtos import UpdateGameDTO, GameResponseDTO
from src.game.domain.game_repository import GameRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.platform.domain.platform_repository import PlatformRepository

from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.game.application.servicies.game_validator import _to_update_game_validator

class UpdateGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository, platform_repository: PlatformRepository):
        self._repo = game_repository
        self._repo_platform = platform_repository

    # se encarga de buscar el juego por el id, si no lo encuentra lanza un error, si lo encuentra actualiza los campos que vienen en el dto y devuelve un dto con los datos actualizados del juego
    async def execute_by_id(self, game_id: str, dto: UpdateGameDTO) -> GameResponseDTO:
        # busca el id del juego
        game = await self._repo.find_by_id(game_id)
        # si no existe lanza un error
        if not game:
            raise EntityNotFoundException("Juego", game_id)

        # solo actualiza los campos que vienen en el DTO, es decir debe tener los mismo campos que UpdateGameDTO
        if dto.release_date is not None:
            game.release_date = dto.release_date
        if dto.publisher is not None:
            game.publisher = dto.publisher
        # **puedes llegar a pensar que si platform no viene en el update dto lo cambiara por None, pero no es asi, al no pasar por este bloque nunca lo cambia**
        if dto.platform is not None:
            platform = await _to_update_game_validator(dto, self._repo_platform)
            game.platform = dto.platform
        if dto.description is not None:
            game.description = dto.description
        if dto.status is not None:
            # aqui es mejor que estea esta comprobacion, nunca en el dto, siempre en el caso de uso
            game.discontinued_changed_to_inactive(dto.status)
            game.status = dto.status
        

        # actualiza la fecha de actualización del juego
        game._touch()
        # actualiza el juego con los datos ingresados
        updated = await self._repo.update_by_id(game)

        # **y si es que lo cambio obtendra el valor para imprimirlo en el response dto**
        platform = await self._repo_platform.find_by_id(updated.platform)

        # dto de respuesta despues de la actualización
        return GameResponseDTO(
            id=updated.id,
            title=updated.title,
            genre=updated.genre,
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            release_date=updated.release_date,
            publisher=updated.publisher,
            developer=updated.developer,
            status=updated.status,
            description=updated.description,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
    
    async def execute_by_title(self, game_id: str, dto: UpdateGameDTO) -> GameResponseDTO:
        game = await self._repo.find_by_title(game_id)
        if not game:
            raise EntityNotFoundException("Juego", game_id)

        if dto.release_date is not None:
            game.release_date = dto.release_date
        if dto.publisher is not None:
            game.publisher = dto.publisher
        if dto.platform is not None:
            platform = await _to_update_game_validator(game, self._repo_platform)
            game.platform = dto.platform
        if dto.description is not None:
            game.description = dto.description
        if dto.status is not None:
            game.discontinued_changed_to_inactive(dto.status)
            game.status = dto.status

        game._touch()
        updated = await self._repo.update_by_id(game)

        platform = await self._repo_platform.find_by_id(updated.platform)

        return GameResponseDTO(
            id=updated.id,
            title=updated.title,
            genre=updated.genre,
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            release_date=updated.release_date,
            publisher=updated.publisher,
            developer=updated.developer,
            status=updated.status,
            description=updated.description,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )