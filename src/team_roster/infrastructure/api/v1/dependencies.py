from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.team_roster.infrastructure.repositories.sqlalchemy_team_roster_repository import SQLAlchemyTeamRosterRepository
from src.team_roster.application.use_cases.create_team_roster import CreateTeamRosterUseCase
from src.team_roster.application.use_cases.get_team_roster import GetTeamRosterUseCase
from  src.team_roster.application.use_cases.add_player import AddPlayerToRosterUseCase
from  src.team_roster.application.use_cases.remove_player import RemovePlayerFromRosterUseCase
from  src.team_roster.application.use_cases.set_captain import SetCaptainToRosterUseCase
from src.team_roster.application.use_cases.delete_team_roster import DeleteTeamRosterUseCase

from src.team.infrastructure.repositories.sqlalchemy_team_repository import SQLAlchemyTeamRepository
from src.player.infrastructure.repositories.sqlalchemy_player_repository import SQLAlchemyPlayerRepository

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_team_roster_repository(session: SessionDep) -> SQLAlchemyTeamRosterRepository:
    return SQLAlchemyTeamRosterRepository(session)

def get_team_repository(session: SessionDep) -> SQLAlchemyTeamRepository:
    return SQLAlchemyTeamRepository(session)

def get_player_repository(session: SessionDep) -> SQLAlchemyPlayerRepository:
    return SQLAlchemyPlayerRepository(session)


TeamRosterRepoDep = Annotated[SQLAlchemyTeamRosterRepository, Depends(get_team_roster_repository)]
TeamRepoDep = Annotated[SQLAlchemyTeamRepository, Depends(get_team_repository)]
PlayerRepoDep = Annotated[SQLAlchemyPlayerRepository, Depends(get_player_repository)]


def get_create_team_roster_use_case(repo: TeamRosterRepoDep, repo_team: TeamRepoDep, repo_player: PlayerRepoDep) -> CreateTeamRosterUseCase:
    return CreateTeamRosterUseCase(repo, repo_team, repo_player)


def get_get_team_roster_use_case(repo: TeamRosterRepoDep, repo_team: TeamRepoDep, repo_player: PlayerRepoDep) -> GetTeamRosterUseCase:
    return GetTeamRosterUseCase(repo, repo_team, repo_player)


def get_add_player_use_case(repo: TeamRosterRepoDep, repo_team: TeamRepoDep, repo_player: PlayerRepoDep) -> AddPlayerToRosterUseCase:
    return AddPlayerToRosterUseCase(repo, repo_team, repo_player)

def get_remove_player_use_case(repo: TeamRosterRepoDep, repo_team: TeamRepoDep, repo_player: PlayerRepoDep) -> RemovePlayerFromRosterUseCase:
    return RemovePlayerFromRosterUseCase(repo, repo_team, repo_player)

def get_set_captain_use_case(repo: TeamRosterRepoDep, repo_team: TeamRepoDep, repo_player: PlayerRepoDep) -> SetCaptainToRosterUseCase:
    return SetCaptainToRosterUseCase(repo, repo_team, repo_player)

def get_delete_team_roster_use_case(repo: TeamRosterRepoDep) -> DeleteTeamRosterUseCase:
    return DeleteTeamRosterUseCase(repo)
