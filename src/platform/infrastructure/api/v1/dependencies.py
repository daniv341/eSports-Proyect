from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.platform.infrastructure.repositories.sqlalchemy_platform_repository import SQLAlchemyPlatformRepository
from src.platform.application.use_cases.create_platform import CreatePlatformUseCase
from src.platform.application.use_cases.get_platform import GetPlatformUseCase
from src.platform.application.use_cases.update_platform import UpdatePlatformUseCase
from src.platform.application.use_cases.delete_platform import DeletePlatformUseCase

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_platform_repository(session: SessionDep) -> SQLAlchemyPlatformRepository:
    return SQLAlchemyPlatformRepository(session)


PlatformRepoDep = Annotated[SQLAlchemyPlatformRepository, Depends(get_platform_repository)]


def get_create_platform_use_case(repo: PlatformRepoDep) -> CreatePlatformUseCase:
    return CreatePlatformUseCase(repo)


def get_get_platform_use_case(repo: PlatformRepoDep) -> GetPlatformUseCase:
    return GetPlatformUseCase(repo)


def get_update_platform_use_case(repo: PlatformRepoDep) -> UpdatePlatformUseCase:
    return UpdatePlatformUseCase(repo)


def get_delete_platform_use_case(repo: PlatformRepoDep) -> DeletePlatformUseCase:
    return DeletePlatformUseCase(repo)
