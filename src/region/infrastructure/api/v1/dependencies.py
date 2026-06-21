from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.region.infrastructure.repositories.sqlalchemy_region_repository import SQLAlchemyRegionRepository
from src.region.application.use_cases.create_region import CreateRegionUseCase
from src.region.application.use_cases.get_region import GetRegionUseCase
from src.region.application.use_cases.update_region import UpdateRegionUseCase
from src.region.application.use_cases.delete_region import DeleteRegionUseCase

SessionDep = Annotated[AsyncSession, Depends(get_session)]

def get_region_repository(session: SessionDep) -> SQLAlchemyRegionRepository:
    return SQLAlchemyRegionRepository(session) 

GameRepoDep = Annotated[SQLAlchemyRegionRepository, Depends(get_region_repository)]

def get_create_region_use_case(repo: GameRepoDep) -> CreateRegionUseCase:
    return CreateRegionUseCase(repo)

def get_get_region_use_case(repo: GameRepoDep) -> GetRegionUseCase:
    return GetRegionUseCase(repo)

def get_update_region_use_case(repo: GameRepoDep) -> UpdateRegionUseCase:
    return UpdateRegionUseCase(repo)

def get_delete_region_use_case(repo: GameRepoDep) -> DeleteRegionUseCase:
    return DeleteRegionUseCase(repo)