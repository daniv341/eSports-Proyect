from src.player.application.ports.player_dtos import PlayerResponseDTO, PlayerListResponseDTO
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class GetPlayerUseCase:
    def __init__(self, player_repository: PlayerRepository):
        self._repo = player_repository

    async def execute_by_id(self, player_id: str) -> PlayerResponseDTO:
        player = await self._repo.find_by_id(player_id)
        if not player:
            raise EntityNotFoundException("Jugador", player_id)

        return PlayerResponseDTO(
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
        )
    
    async def execute_by__user_id(self, user_id: str) -> PlayerResponseDTO:
        player = await self._repo.find_by_user_id(user_id)
        if not player:
            raise EntityNotFoundException("Jugador", user_id)

        return PlayerResponseDTO(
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
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> PlayerListResponseDTO:
        players = await self._repo.find_all(skip=skip, limit=limit)

        player_dtos = [
            PlayerResponseDTO(
                id=p.id,
                user_id=p.user_id,
                username=p.username,
                full_name=p.full_name,
                country=p.country,
                date_of_birth=p.date_of_birth,
                main_game=p.main_game,
                platform=p.platform,
                status=p.status,
                bio=p.bio,
                avatar_url=p.avatar_url,
                total_wins=p.total_wins,
                total_losses=p.total_losses,
                total_earnings=p.total_earnings,
                created_at=p.created_at,
                updated_at=p.updated_at,
            )
            for p in players
        ]

        return PlayerListResponseDTO(
            players=player_dtos,
            total=len(player_dtos),
            skip=skip,
            limit=limit,
        )
