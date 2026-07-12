from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.team.infrastructure.repositories.sqlalchemy_team_repository import SQLAlchemyTeamRepository
from src.team.application.use_cases.create_team import CreateTeamUseCase
from src.team.application.use_cases.get_team import GetTeamUseCase
from src.team.application.use_cases.update_team import UpdateTeamUseCase
from src.team.application.use_cases.delete_team import DeleteTeamUseCase

from src.region.infrastructure.repositories.sqlalchemy_region_repository import SQLAlchemyRegionRepository

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_team_repository(session: SessionDep) -> SQLAlchemyTeamRepository:
    return SQLAlchemyTeamRepository(session)

def get_region_repository(session: SessionDep) -> SQLAlchemyRegionRepository:
    return SQLAlchemyRegionRepository(session)

TeamRepoDep = Annotated[SQLAlchemyTeamRepository, Depends(get_team_repository)]
RegionRepoDep = Annotated[SQLAlchemyRegionRepository, Depends(get_region_repository)]

def get_create_team_use_case(repo: TeamRepoDep, repo_region: RegionRepoDep) -> CreateTeamUseCase:
    return CreateTeamUseCase(repo, repo_region)


def get_get_team_use_case(repo: TeamRepoDep, repo_region: RegionRepoDep) -> GetTeamUseCase:
    return GetTeamUseCase(repo, repo_region)


def get_update_team_use_case(repo: TeamRepoDep, repo_region: RegionRepoDep) -> UpdateTeamUseCase:
    return UpdateTeamUseCase(repo, repo_region)


def get_delete_team_use_case(repo: TeamRepoDep) -> DeleteTeamUseCase:
    return DeleteTeamUseCase(repo)
