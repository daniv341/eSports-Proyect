from src.user.domain.user_repository import UserRepository
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, InvalidValueException 


class DeleteUserUseCase:
    def __init__(self, user_repository: UserRepository, player_repository: PlayerRepository):
        self._repo = user_repository
        self._repo_player = player_repository

    async def execute(self, user_id: str) -> None:
        existing_player = await self._repo_player.find_by_user_id(user_id)
        if existing_player:
            raise InvalidValueException("no puedes eliminar un user con un player asignado")
        
        user = await self._repo.find_by_id(user_id)
        if not user:
            raise EntityNotFoundException("User", user_id)

        await self._repo.delete(user_id)
