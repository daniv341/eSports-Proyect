from ulid import ULID

from src.player.application.ports.player_dtos import CreatePlayerDTO, PlayerResponseDTO
from src.player.domain.player import Player
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException, EntityNotFoundException

from src.user.domain.user_repository import UserRepository


class CreatePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository, user_repository: UserRepository):
        self._repo = player_repository
        self._repo_user = user_repository

    async def execute(self, dto: CreatePlayerDTO) -> PlayerResponseDTO:
        # comprobar que el user_id exista, de lo contrario lanza error
        user = await self._repo_user.find_by_id(dto.user_id)
        if not user:
            raise EntityNotFoundException("User", dto.user_id)
        
        # Verificar unicidad de user_id
        existing_user_id = await self._repo.find_by_user_id(dto.user_id)
        if existing_user_id:
            raise EntityAlreadyExistsException("Jugador", "user_id", dto.user_id)
        
        # Verificar unicidad de username
        existing_username = await self._repo.find_by_username(dto.username)
        if existing_username:
            raise EntityAlreadyExistsException("Jugador", "username", dto.username)

        # Crear entidad de dominio
        player = Player(
            id=str(ULID()),
            user_id=dto.user_id,
            username=dto.username,
            full_name=dto.full_name,
            country=dto.country,
            date_of_birth=dto.date_of_birth,
            main_game=dto.main_game,
            platform=dto.platform,
            bio=dto.bio,
            avatar_url=dto.avatar_url,
        )

        saved = await self._repo.save(player)

        return PlayerResponseDTO(
            id=saved.id,
            user_id=saved.user_id,
            username=saved.username,
            full_name=saved.full_name,
            country=saved.country,
            date_of_birth=saved.date_of_birth,
            main_game=saved.main_game,
            platform=saved.platform,
            status=saved.status,
            bio=saved.bio,
            avatar_url=saved.avatar_url,
            total_wins=saved.total_wins,
            total_losses=saved.total_losses,
            total_earnings=saved.total_earnings,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
