from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.game.infrastructure.repositories.sqlalchemy_game_repository import SQLAlchemyGameRepository
from src.game.application.use_cases.create_game import CreateGameUseCase
from src.game.application.use_cases.get_game import GetGameUseCase
from src.game.application.use_cases.update_game import UpdateGameUseCase
from src.game.application.use_cases.delete_game import DeleteGameUseCase

from src.platform.infrastructure.repositories.sqlalchemy_platform_repository import SQLAlchemyPlatformRepository

# nose, investigar
SessionDep = Annotated[AsyncSession, Depends(get_session)]

# get_game_repository devuelve una instancia de SQLAlchemyGameRepository, que es el repositorio concreto que se va a usar para interactuar con la base de datos
def get_game_repository(session: SessionDep) -> SQLAlchemyGameRepository:
    return SQLAlchemyGameRepository(session)

def get_platform_repository(session: SessionDep) -> SQLAlchemyPlatformRepository:
    return SQLAlchemyPlatformRepository(session)

# GameRepoDep representa una dependencia de SQLAlchemyGameRepository, que se inyecta en los casos de uso para que puedan usar el repositorio sin preocuparse por cómo se crea o se configura
GameRepoDep = Annotated[SQLAlchemyGameRepository, Depends(get_game_repository)]
PlatformRepoDep = Annotated[SQLAlchemyPlatformRepository, Depends(get_platform_repository)]

# get_create_game_use_case devuelve una instancia de CreateGameUseCase, que es el caso de uso concreto para crear un juego
def get_create_game_use_case(repo: GameRepoDep, repo_platform: PlatformRepoDep) -> CreateGameUseCase:
    return CreateGameUseCase(repo, repo_platform)

# get_get_game_use_case devuelve una instancia de GetGameUseCase, que es el caso de uso concreto para obtener un juego
def get_get_game_use_case(repo: GameRepoDep, repo_platform: PlatformRepoDep) -> GetGameUseCase:
    return GetGameUseCase(repo, repo_platform)

# get_update_game_use_case devuelve una instancia de UpdateGameUseCase, que es el caso de uso concreto para actualizar un juego
def get_update_game_use_case(repo: GameRepoDep, repo_platform: PlatformRepoDep) -> UpdateGameUseCase:
    return UpdateGameUseCase(repo, repo_platform)

# get_delete_game_use_case devuelve una instancia de DeleteGameUseCase, que es el caso de uso concreto para eliminar un juego
def get_delete_game_use_case(repo: GameRepoDep) -> DeleteGameUseCase:
    return DeleteGameUseCase(repo)

