from src.player.domain.player import Player
from src.player.application.ports.player_dtos import PlayerResponseDTO
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, EntityAlreadyExistsException

from src.player.domain.player_repository import PlayerRepository
from src.user.domain.user_repository import UserRepository
from src.game.domain.game_repository import GameRepository
from src.region.domain.region_repository import RegionRepository
from src.platform.domain.platform_repository import PlatformRepository

from src.game.application.ports.game_dtos import GameResponseShortDTO
from src.region.application.ports.region_dtos import RegionResponseShortDTO
from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

from src.game.domain.game import Game
from src.region.domain.region import Region
from src.platform.domain.platform import Platform

# todas estas funciones es para validar si una llave foranea ya existe o si el objeto al que se quiere asociar existe
async def _to_player_unicity(player: Player, player_repository: PlayerRepository) -> None:
     # Verificar unicidad de user_id
        existing_user_id = await player_repository.find_by_user_id(player.user_id)
        if existing_user_id:
            raise EntityAlreadyExistsException("Jugador", "user_id", player.user_id)
        
        # Verificar unicidad de username
        existing_username = await player_repository.find_by_username(player.username)
        if existing_username:
            raise EntityAlreadyExistsException("Jugador", "username", player.username)
        
        return None

async def _to_player_validator(player: Player, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository) -> tuple[Game, Region, Platform]:   
        # comprobar que el user_id exista, de lo contrario lanza error
        user = await user_repository.find_by_id(player.user_id)
        if not user:
            raise EntityNotFoundException("User", player.user_id)
        
        # comprobar que el game exista, de lo contrario lanza error
        game = await game_repository.find_by_id(player.game)
        if not game:
            raise EntityNotFoundException("Game", player.game)
        
        # comprobar que el country exista, de lo contrario lanza error
        country = await region_repository.find_by_id(player.country)
        if not country:
            raise EntityNotFoundException("Country", player.country)
        
        # comprobar que el platform exista, de lo contrario lanza error
        platform = await platform_repository.find_by_id(player.platform)
        if not platform:
            raise EntityNotFoundException("Platform", player.platform)
        
        return game, country, platform

async def _to_update_player_validator(player: Player, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository) -> tuple[Game | None, Region | None, Platform | None]:   
        game = None
        country = None
        platform = None
        
        user = await user_repository.find_by_id(player.user_id)
        if not user:
            raise EntityNotFoundException("User", player.user_id)
        
        # comprobar que el game exista, de lo contrario lanza error
        game = await game_repository.find_by_id(player.game)
        if not game:
            raise EntityNotFoundException("Game", player.game)
        
        # comprobar que el country exista, de lo contrario lanza error
        country = await region_repository.find_by_id(player.country)
        if not country:
            raise EntityNotFoundException("Country", player.country)
        
        # comprobar que el platform exista, de lo contrario lanza error
        platform = await platform_repository.find_by_id(player.platform)
        if not platform:
            raise EntityNotFoundException("Platform", player.platform)
        
        return game, country, platform

async def _to_player_response(player: Player, user_repository: UserRepository, game_repository: GameRepository, region_repository: RegionRepository, platform_repository: PlatformRepository) -> PlayerResponseDTO:
        # comprobar que el user_id exista, de lo contrario lanza error
        user = await user_repository.find_by_id(player.user_id)
        if not user:
            raise EntityNotFoundException("User", player.user_id)
        
        # comprobar que el game exista, de lo contrario lanza error
        game = await game_repository.find_by_id(player.game)
        if not game:
            raise EntityNotFoundException("Game", player.game)
        
        # comprobar que el country exista, de lo contrario lanza error
        country = await region_repository.find_by_id(player.country)
        if not country:
            raise EntityNotFoundException("Country", player.country)
        
        # comprobar que el platform exista, de lo contrario lanza error
        platform = await platform_repository.find_by_id(player.platform)
        if not platform:
            raise EntityNotFoundException("Platform", player.platform)
        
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


        