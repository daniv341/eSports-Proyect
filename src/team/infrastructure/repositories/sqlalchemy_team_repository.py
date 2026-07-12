from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.team.domain.team import Team
from src.team.domain.team_repository import TeamRepository
from src.team.infrastructure.repositories.team_mapper import TeamMapper
from src.team.infrastructure.repositories.team_model import TeamModel


class SQLAlchemyTeamRepository(TeamRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, team: Team) -> Team:
        model = TeamMapper.to_model(team)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return TeamMapper.to_domain(model)

    async def find_by_id(self, team_id: str) -> Team | None:
        result = await self._session.execute(
            select(TeamModel).where(TeamModel.id == team_id)
        )
        model = result.scalar_one_or_none()
        return TeamMapper.to_domain(model) if model else None
    
    async def find_by_name(self, team_name: str) -> Team | None:
        result = await self._session.execute(
            select(TeamModel).where(TeamModel.name == team_name)
        )
        model = result.scalar_one_or_none()
        return TeamMapper.to_domain(model) if model else None

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Team]:
        result = await self._session.execute(
            select(TeamModel).offset(skip).limit(limit)
        )
        models = result.scalars().all()
        return [TeamMapper.to_domain(m) for m in models]

    async def update(self, team: Team) -> Team:
        result = await self._session.execute(
            select(TeamModel).where(TeamModel.id == team.id)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"TeamModel con id \"{team.id}\" no encontrado.")

        model.name = team.name
        model.tag = team.tag
        model.logo_url = team.logo_url
        model.status = team.status
        model.updated_at = team.updated_at

        await self._session.flush()
        await self._session.refresh(model)
        return TeamMapper.to_domain(model)

    async def delete(self, team_id: str) -> None:
        result = await self._session.execute(
            select(TeamModel).where(TeamModel.id == team_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()
