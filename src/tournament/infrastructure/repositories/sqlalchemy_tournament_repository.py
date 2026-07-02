from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.tournament.domain.tournament import Tournament
from src.tournament.domain.tournament_repository import TournamentRepository
from src.tournament.infrastructure.repositories.tournament_mapper import TournamentMapper
from src.tournament.infrastructure.repositories.tournament_model import TournamentModel


class SQLAlchemyTournamentRepository(TournamentRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, tournament: Tournament) -> Tournament:
        model = TournamentMapper.to_model(tournament)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return TournamentMapper.to_domain(model)

    async def find_by_id(self, tournament_id: str) -> Tournament | None:
        result = await self._session.execute(
            select(TournamentModel).where(TournamentModel.id == tournament_id)
        )
        model = result.scalar_one_or_none()
        return TournamentMapper.to_domain(model) if model else None

    async def find_by_name(self, tournament_name: str) -> Tournament | None:
        result = await self._session.execute(
            select(TournamentModel).where(TournamentModel.name == tournament_name)
        )
        model = result.scalar_one_or_none()
        return TournamentMapper.to_domain(model) if model else None

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Tournament]:
        result = await self._session.execute(
            select(TournamentModel).offset(skip).limit(limit)
        )
        models = result.scalars().all()
        return [TournamentMapper.to_domain(m) for m in models]

    async def update(self, tournament: Tournament) -> Tournament:
        result = await self._session.execute(
            select(TournamentModel).where(TournamentModel.id == tournament.id)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"TournamentModel con id \"{tournament.id}\" no encontrado.")

        model.status = tournament.status
        model.description = tournament.description
        model.start_date = tournament.start_date
        model.end_date = tournament.end_date
        model.prize_pool = tournament.prize_pool

        await self._session.flush()
        await self._session.refresh(model)
        return TournamentMapper.to_domain(model)

    async def delete(self, tournament_id: str) -> None:
        result = await self._session.execute(
            select(TournamentModel).where(TournamentModel.id == tournament_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()
