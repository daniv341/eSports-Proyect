from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.player.infrastructure.repositories.sqlalchemy_player_repository import SQLAlchemyPlayerRepository
from src.user.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.player.application.use_cases.create_player import CreatePlayerUseCase
from src.player.application.use_cases.get_player import GetPlayerUseCase
from src.player.application.use_cases.update_player import UpdatePlayerUseCase
from src.player.application.use_cases.delete_player import DeletePlayerUseCase

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_player_repository(session: SessionDep) -> SQLAlchemyPlayerRepository:
    return SQLAlchemyPlayerRepository(session)

def get_user_repository(session: SessionDep) -> SQLAlchemyUserRepository:
    return SQLAlchemyUserRepository(session)


PlayerRepoDep = Annotated[SQLAlchemyPlayerRepository, Depends(get_player_repository)]
UserRepoDep = Annotated[SQLAlchemyUserRepository, Depends(get_user_repository)]


def get_create_player_use_case(repo: PlayerRepoDep, repo_user: UserRepoDep) -> CreatePlayerUseCase:
    return CreatePlayerUseCase(repo, repo_user)


def get_get_player_use_case(repo: PlayerRepoDep) -> GetPlayerUseCase:
    return GetPlayerUseCase(repo)


def get_update_player_use_case(repo: PlayerRepoDep) -> UpdatePlayerUseCase:
    return UpdatePlayerUseCase(repo)


def get_delete_player_use_case(repo: PlayerRepoDep) -> DeletePlayerUseCase:
    return DeletePlayerUseCase(repo)
