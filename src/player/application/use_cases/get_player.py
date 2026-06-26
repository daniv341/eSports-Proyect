from src.player.application.ports.player_dtos import PlayerResponseDTO, PlayerListResponseDTO
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.user.domain.user_repository import UserRepository
from src.game.domain.game_repository import GameRepository
from src.region.domain.region_repository import RegionRepository
from src.platform.domain.platform_repository import PlatformRepository

from src.game.application.ports.game_dtos import GameResponseShortDTO
from src.region.application.ports.region_dtos import RegionResponseShortDTO
from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.player.application.servicies.player_validator import _to_player_response, _to_player_validator

class GetPlayerUseCase:
    def __init__(self, player_repository: PlayerRepository, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository):
        self._repo = player_repository
        self._repo_user = user_repository
        self._repo_game = game_repository
        self._repo_region = region_repository
        self._repo_platform = platform_repository

    async def execute_by_id(self, player_id: str) -> PlayerResponseDTO:
        player = await self._repo.find_by_id(player_id)
        if not player:
            raise EntityNotFoundException("Jugador", player_id)
        
        game, country, platform = await _to_player_validator(player, self._repo_user, self._repo_game, self._repo_region, self._repo_platform)

        return PlayerResponseDTO(
            id=player.id,
            user_id=player.user_id,
            username=player.username,
            full_name=player.full_name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            date_of_birth=player.date_of_birth,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            status=player.status,
            bio=player.bio,
            avatar_url=player.avatar_url,
            created_at=player.created_at,
            updated_at=player.updated_at,
        )

    
    async def execute_by__user_id(self, user_id: str) -> PlayerResponseDTO:
        player = await self._repo.find_by_user_id(user_id)
        if not player:
            raise EntityNotFoundException("Jugador", user_id)
        
        game, country, platform = await _to_player_validator(player, self._repo_user, self._repo_game, self._repo_region, self._repo_platform)

        return PlayerResponseDTO(
            id=player.id,
            user_id=player.user_id,
            username=player.username,
            full_name=player.full_name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            date_of_birth=player.date_of_birth,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            status=player.status,
            bio=player.bio,
            avatar_url=player.avatar_url,
            created_at=player.created_at,
            updated_at=player.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> PlayerListResponseDTO:
        players = await self._repo.find_all(skip=skip, limit=limit)

        player_dtos = [
            await _to_player_response(p, self._repo_user, self._repo_game, self._repo_region, self._repo_platform)
            for p in players
        ]

        return PlayerListResponseDTO(
            players=player_dtos,
            total=len(player_dtos),
            skip=skip,
            limit=limit,
        )
