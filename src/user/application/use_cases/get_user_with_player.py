from src.user.application.ports.user_dtos import UserWithPlayerResponseDTO
from src.user.domain.user_repository import UserRepository
from src.player.domain.player_repository import PlayerRepository
from src.player.application.ports.player_dtos import PlayerResponseDTO
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, InvalidValueException

# se debe importar ambos repositorios user y player(padre e hijo)
class GetUserWithPlayerUseCase:
    def __init__(self, user_repository: UserRepository, player_repository: PlayerRepository):
        self._repo = user_repository
        self._repo_player = player_repository

    async def execute_by_id_with_player(self, user_id: str) -> UserWithPlayerResponseDTO:
        user = await self._repo.find_by_id(user_id)
        if not user:
            raise EntityNotFoundException("User", user_id)
        
        # con el repositorio de player importado puedes acceder a la funcion find_by_user_id para obtener el player con el user_id
        player = await self._repo_player.find_by_user_id(user_id)

        # si no tiene, entonces devuelve nada y lanza el error
        if not player:
            raise InvalidValueException("este user no tiene un player asignado")

        # aunque pareza absurdo tienes que mostrar TODOS los atributos de player
        return UserWithPlayerResponseDTO(
            id=user.id,
            player=PlayerResponseDTO(
                id=player.id,
                user_id=player.user_id,
                username=player.username,
                full_name=player.full_name,
                country=player.country,
                date_of_birth=player.date_of_birth,
                main_game=player.main_game,
                platform=player.platform,
                status=player.status,
                bio=player.bio,
                avatar_url=player.avatar_url,
                total_wins=player.total_wins,
                total_losses=player.total_losses,
                total_earnings=player.total_earnings,
                created_at=player.created_at,
                updated_at=player.updated_at,
                ),
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )