from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.player.infrastructure.repositories.sqlalchemy_player_repository import SQLAlchemyPlayerRepository
from src.player.application.use_cases.create_player import CreatePlayerUseCase
from src.player.application.use_cases.get_player import GetPlayerUseCase
from src.player.application.use_cases.update_player import UpdatePlayerUseCase
from src.player.application.use_cases.delete_player import DeletePlayerUseCase

from src.user.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.game.infrastructure.repositories.sqlalchemy_game_repository import SQLAlchemyGameRepository
from src.region.infrastructure.repositories.sqlalchemy_region_repository import SQLAlchemyRegionRepository
from src.platform.infrastructure.repositories.sqlalchemy_platform_repository import SQLAlchemyPlatformRepository

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_player_repository(session: SessionDep) -> SQLAlchemyPlayerRepository:
    return SQLAlchemyPlayerRepository(session)

def get_user_repository(session: SessionDep) -> SQLAlchemyUserRepository:
    return SQLAlchemyUserRepository(session)

def get_game_repository(session: SessionDep) -> SQLAlchemyGameRepository:
    return SQLAlchemyGameRepository(session)

def get_region_repository(session: SessionDep) -> SQLAlchemyRegionRepository:
    return SQLAlchemyRegionRepository(session)

def get_platform_repository(session: SessionDep) -> SQLAlchemyPlatformRepository:
    return SQLAlchemyPlatformRepository(session)


PlayerRepoDep = Annotated[SQLAlchemyPlayerRepository, Depends(get_player_repository)]
UserRepoDep = Annotated[SQLAlchemyUserRepository, Depends(get_user_repository)]
GameRepoDep = Annotated[SQLAlchemyGameRepository, Depends(get_game_repository)]
RegionRepoDep = Annotated[SQLAlchemyRegionRepository, Depends(get_region_repository)]
PlatformRepoDep = Annotated[SQLAlchemyPlatformRepository, Depends(get_platform_repository)]

def get_create_player_use_case(repo: PlayerRepoDep, repo_user: UserRepoDep, repo_game: GameRepoDep, repo_region: RegionRepoDep, repo_platform: PlatformRepoDep) -> CreatePlayerUseCase:
    return CreatePlayerUseCase(repo, repo_user, repo_game, repo_region, repo_platform)


def get_get_player_use_case(repo: PlayerRepoDep,repo_user: UserRepoDep,  repo_game: GameRepoDep, repo_region: RegionRepoDep, repo_platform: PlatformRepoDep) -> GetPlayerUseCase:
    return GetPlayerUseCase(repo, repo_user, repo_game, repo_region, repo_platform)


def get_update_player_use_case(repo: PlayerRepoDep,repo_user: UserRepoDep,  repo_game: GameRepoDep, repo_region: RegionRepoDep, repo_platform: PlatformRepoDep) -> UpdatePlayerUseCase:
    return UpdatePlayerUseCase(repo, repo_user, repo_game, repo_region, repo_platform)


def get_delete_player_use_case(repo: PlayerRepoDep) -> DeletePlayerUseCase:
    return DeletePlayerUseCase(repo)
