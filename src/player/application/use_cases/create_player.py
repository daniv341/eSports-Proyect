from ulid import ULID

from src.player.application.ports.player_dtos import CreatePlayerDTO, PlayerResponseDTO
from src.player.domain.player import Player
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException


class CreatePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository):
        self._repo = player_repository

    async def execute(self, dto: CreatePlayerDTO) -> PlayerResponseDTO:
        # Verificar unicidad
        existing_username = await self._repo.find_by_username(dto.username)
        if existing_username:
            raise EntityAlreadyExistsException("Jugador", "username", dto.username)

        existing_email = await self._repo.find_by_email(dto.email)
        if existing_email:
            raise EntityAlreadyExistsException("Jugador", "email", dto.email)

        # Crear entidad de dominio
        player = Player(
            id=str(ULID()),
            username=dto.username,
            email=dto.email,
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
            username=saved.username,
            email=saved.email,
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
            win_rate=saved.win_rate,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
