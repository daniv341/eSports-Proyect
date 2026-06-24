from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.user.infrastructure.repositories.sqlalchemy_user_repository import SQLAlchemyUserRepository
from src.player.infrastructure.repositories.sqlalchemy_player_repository import SQLAlchemyPlayerRepository
from src.user.application.use_cases.create_user import CreateUserUseCase
from src.user.application.use_cases.login_user import LoginUserUseCase
from src.user.application.use_cases.logout_user import LogoutUserUseCase
from src.user.application.use_cases.get_user import GetUserUseCase
from src.user.application.use_cases.get_user_with_player import GetUserWithPlayerUseCase
from src.user.application.use_cases.update_user import UpdateUserUseCase
from src.user.application.use_cases.delete_user import DeleteUserUseCase

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_user_repository(session: SessionDep) -> SQLAlchemyUserRepository:
    return SQLAlchemyUserRepository(session)

#aunque parezca absurdo, te traes TODOS el repositorio de player
def get_player_repository(session: SessionDep) -> SQLAlchemyPlayerRepository:
    return SQLAlchemyPlayerRepository(session)


UserRepoDep = Annotated[SQLAlchemyUserRepository, Depends(get_user_repository)]
PlayerRepoDep = Annotated[SQLAlchemyPlayerRepository, Depends(get_player_repository)]

def get_create_user_use_case(repo: UserRepoDep) -> CreateUserUseCase:
    return CreateUserUseCase(repo)


# obtiene el repositorio de usuarios y retorna una instancia de LoginUserUseCase
def get_login_use_case(repo=Depends(get_user_repository)):
    return LoginUserUseCase(repo)


def get_logout_use_case():
    return LogoutUserUseCase()


def get_get_user_use_case(repo: UserRepoDep) -> GetUserUseCase:
    return GetUserUseCase(repo)

# esta es la dependencia creada solo para poder imprimir user con player, fijate que le tienes que pasar ambos repositorios
def get_get_user_with_player_use_case(repo: UserRepoDep, repo_player: PlayerRepoDep) -> GetUserWithPlayerUseCase:
    return GetUserWithPlayerUseCase(repo, repo_player)


def get_update_user_use_case(repo: UserRepoDep) -> UpdateUserUseCase:
    return UpdateUserUseCase(repo)


def get_delete_user_use_case(repo: UserRepoDep, repo_player: PlayerRepoDep) -> DeleteUserUseCase:
    return DeleteUserUseCase(repo, repo_player)
