from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.shared.database.engine import get_session
from src.tournament.infrastructure.repositories.sqlalchemy_tournament_repository import SQLAlchemyTournamentRepository
from src.tournament.application.use_cases.create_tournament import CreateTournamentUseCase
from src.tournament.application.use_cases.get_tournament import GetTournamentUseCase
from src.tournament.application.use_cases.update_tournament import UpdateTournamentUseCase
from src.tournament.application.use_cases.delete_tournament import DeleteTournamentUseCase

from src.game.infrastructure.repositories.sqlalchemy_game_repository import SQLAlchemyGameRepository

SessionDep = Annotated[AsyncSession, Depends(get_session)]


def get_tournament_repository(session: SessionDep) -> SQLAlchemyTournamentRepository:
    return SQLAlchemyTournamentRepository(session)

def get_game_repository(session: SessionDep) -> SQLAlchemyGameRepository:
    return SQLAlchemyGameRepository(session)


TournamentRepoDep = Annotated[SQLAlchemyTournamentRepository, Depends(get_tournament_repository)]
GameRepoDep = Annotated[SQLAlchemyGameRepository, Depends(get_game_repository)]


def get_create_tournament_use_case(repo: TournamentRepoDep, repo_game: GameRepoDep) -> CreateTournamentUseCase:
    return CreateTournamentUseCase(repo, repo_game)


def get_get_tournament_use_case(repo: TournamentRepoDep, repo_game: GameRepoDep) -> GetTournamentUseCase:
    return GetTournamentUseCase(repo, repo_game)


def get_update_tournament_use_case(repo: TournamentRepoDep, repo_game: GameRepoDep) -> UpdateTournamentUseCase:
    return UpdateTournamentUseCase(repo, repo_game)


def get_delete_tournament_use_case(repo: TournamentRepoDep) -> DeleteTournamentUseCase:
    return DeleteTournamentUseCase(repo)
