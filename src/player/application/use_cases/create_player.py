from ulid import ULID

from src.player.application.ports.player_dtos import CreatePlayerDTO, PlayerResponseDTO
from src.player.domain.player import Player
from src.player.domain.player_repository import PlayerRepository

from src.user.domain.user_repository import UserRepository
from src.game.domain.game_repository import GameRepository
from src.region.domain.region_repository import RegionRepository
from src.platform.domain.platform_repository import PlatformRepository

from src.game.application.ports.game_dtos import GameResponseShortDTO
from src.region.application.ports.region_dtos import RegionResponseShortDTO
from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.player.application.servicies.player_validator import _to_player_validator, _to_player_unicity

class CreatePlayerUseCase:
    def __init__(self, player_repository: PlayerRepository, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository):
        self._repo = player_repository
        self._repo_user = user_repository
        self._repo_game = game_repository
        self._repo_region = region_repository
        self._repo_platform = platform_repository

    async def execute(self, dto: CreatePlayerDTO) -> PlayerResponseDTO:
        # llamada a la funcion que comprueba si los objetos existen para asociarlos
        game, country, platform = await _to_player_validator(dto, self._repo_user, self._repo_game, self._repo_region, self._repo_platform)

        # llamada a la funcion que comprueba la unicidad de ciertos atributos 
        await _to_player_unicity(dto, self._repo)

        # Crear entidad de dominio
        player = Player(
            id=str(ULID()),
            user_id=dto.user_id,
            username=dto.username,
            full_name=dto.full_name,
            country=dto.country,
            date_of_birth=dto.date_of_birth,
            game=dto.game,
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
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            date_of_birth=saved.date_of_birth,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            platform=PlatformResponseShortDTO(
                console=platform.console
            ),
            status=saved.status,
            bio=saved.bio,
            avatar_url=saved.avatar_url,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
