from src.game.domain.game_repository import GameRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

class DeleteGameUseCase:
    # inyecta el repositorio por el constructor, lo que permite separar al objeto para poder probarlo con un repositorio simulado o mockeado
    def __init__(self, game_repository: GameRepository):
        self._repo = game_repository

    # se encarga de buscar el id del juego para corroborar que exista, si no existe lanza un error, si existe lo borra del repositorio
    async def execute_by_id(self, game_id: str) -> None:
        # busca el id del juego
        game = await self._repo.find_by_id(game_id)
        # si no existe lanza un error
        if not game:
            raise EntityNotFoundException("Juego", game_id)

        # elimina el juego
        await self._repo.delete_by_id(game_id)

    # se encarga de buscar el titulo del juego para corroborar que exista, si no existe lanza un error, si existe lo borra del repositorio
    async def execute_by_title(self, game_title: str) -> None:
        game = await self._repo.find_by_title(game_title)
        if not game:
            raise EntityNotFoundException("Juego", game_title)

        await self._repo.delete_by_title(game_title)