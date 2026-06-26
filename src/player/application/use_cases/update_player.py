from src.player.application.ports.player_dtos import UpdatePlayerDTO, PlayerResponseDTO
from src.player.domain.player_repository import PlayerRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, EntityAlreadyExistsException

from src.user.domain.user_repository import UserRepository
from src.game.domain.game_repository import GameRepository
from src.region.domain.region_repository import RegionRepository
from src.platform.domain.platform_repository import PlatformRepository

from src.game.application.ports.game_dtos import GameResponseShortDTO
from src.region.application.ports.region_dtos import RegionResponseShortDTO
from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.player.application.servicies.player_validator import _to_update_player_validator

class UpdatePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository):
        self._repo = player_repository
        self._repo_user = user_repository
        self._repo_game = game_repository
        self._repo_region = region_repository
        self._repo_platform = platform_repository

    async def execute(self, player_id: str, dto: UpdatePlayerDTO) -> PlayerResponseDTO:
        player = await self._repo.find_by_id(player_id)
        if not player:
            raise EntityNotFoundException("Jugador", player_id)
        
        game, country, platform = await _to_update_player_validator(dto, self._repo_user, self._repo_game, self._repo_region, self._repo_platform)

        # Solo actualiza los campos que vienen en el DTO
        if dto.full_name is not None:
            player.full_name = dto.full_name
        if dto.country is not None:
            player.country = dto.country
        if dto.game is not None:
            player.game = dto.game
        if dto.platform is not None:
            player.platform = dto.platform
        if dto.status is not None:
            # aqui es mejor que estea esta comprobacion, nunca en el dto, siempre en el caso de uso
            player.banned_changed_to_suspended(dto.status)
            player.status = dto.status
        if dto.bio is not None:
            player.bio = dto.bio
        if dto.avatar_url is not None:
            player.avatar_url = dto.avatar_url

        player._touch()
        updated = await self._repo.update(player)

        game = await self._repo_game.find_by_id(updated.game)
        country = await self._repo_region.find_by_id(updated.country)
        platform = await self._repo_platform.find_by_id(updated.platform)

        return PlayerResponseDTO(
            id=updated.id,
            user_id=updated.user_id,
            username=updated.username,
            full_name=updated.full_name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            date_of_birth=updated.date_of_birth,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            status=updated.status,
            bio=updated.bio,
            avatar_url=updated.avatar_url,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
