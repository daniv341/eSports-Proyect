from src.player.application.ports.player_dtos import UpdatePlayerDTO, PlayerResponseDTO
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, EntityAlreadyExistsException


class UpdatePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository):
        self._repo = player_repository

    async def execute(self, player_id: str, dto: UpdatePlayerDTO) -> PlayerResponseDTO:
        player = await self._repo.find_by_id(player_id)
        if not player:
            raise EntityNotFoundException("Jugador", player_id)

        # aqui es mejor que estea esta comprobacion, nunca en el dto, siempre en el caso de uso
        player.banned_changed_to_suspended(dto.status)

        # Solo actualiza los campos que vienen en el DTO
        if dto.full_name is not None:
            player.full_name = dto.full_name
        if dto.country is not None:
            player.country = dto.country
        if dto.main_game is not None:
            player.main_game = dto.main_game
        if dto.platform is not None:
            player.platform = dto.platform
        if dto.status is not None:
            player.status = dto.status
        if dto.bio is not None:
            player.bio = dto.bio
        if dto.avatar_url is not None:
            player.avatar_url = dto.avatar_url

        player._touch()
        updated = await self._repo.update(player)

        return PlayerResponseDTO(
            id=updated.id,
            user_id=updated.user_id,
            username=updated.username,
            full_name=updated.full_name,
            country=updated.country,
            date_of_birth=updated.date_of_birth,
            main_game=updated.main_game,
            platform=updated.platform,
            status=updated.status,
            bio=updated.bio,
            avatar_url=updated.avatar_url,
            total_wins=updated.total_wins,
            total_losses=updated.total_losses,
            total_earnings=updated.total_earnings,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
