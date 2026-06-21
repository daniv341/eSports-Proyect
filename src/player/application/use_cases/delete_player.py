from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class DeletePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository):
        self._repo = player_repository

    async def execute(self, player_id: str) -> None:
        player = await self._repo.find_by_id(player_id)
        if not player:
            raise EntityNotFoundException("Jugador", player_id)

        await self._repo.delete(player_id)
