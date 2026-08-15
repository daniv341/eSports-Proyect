from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import delete, select
from collections import defaultdict

from src.team_roster.domain.team_roster import TeamRoster
from src.team_roster.domain.team_roster_repository import TeamRosterRepository
from src.team_roster.infrastructure.repositories.team_roster_mapper import TeamRosterMapper
from src.team_roster.infrastructure.repositories.team_roster_model import TeamRosterModel
from src.team_roster.infrastructure.repositories.team_roster_player_model import TeamRosterPlayerModel

class SQLAlchemyTeamRosterRepository(TeamRosterRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, team_roster: TeamRoster) -> TeamRoster:
        model = TeamRosterMapper.to_model(team_roster)
        self._session.add(model)
        await self._session.flush()

        for player_id in team_roster.players:
            self._session.add(TeamRosterPlayerModel(team_roster_id=model.id, player_id=player_id))
        
        await self._session.flush()
        await self._session.refresh(model)
        return TeamRosterMapper.to_domain(model, team_roster.players)

    async def find_by_id(self, team_roster_id: str) -> TeamRoster | None:
        result = await self._session.execute(
            select(TeamRosterModel).where(TeamRosterModel.id == team_roster_id)
        )
        model = result.scalar_one_or_none()

        if not model:
            return None

        result = await self._session.execute(
            select(TeamRosterPlayerModel).where(TeamRosterPlayerModel.team_roster_id == team_roster_id))

        player_models = result.scalars().all()
        player_ids = [player.player_id for player in player_models]
        return TeamRosterMapper.to_domain(model, player_ids)

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[TeamRoster]:
        result = await self._session.execute(
            select(
                TeamRosterModel,
                TeamRosterPlayerModel.player_id
            ).join(
                TeamRosterPlayerModel,
                TeamRosterModel.id == TeamRosterPlayerModel.team_roster_id,
                isouter=True
            ).offset(skip).limit(limit))

        rows = result.all()
        rosters = {}

        for roster_model, player_id in rows:
            if roster_model.id not in rosters:
                rosters[roster_model.id] = {
                    "model": roster_model,
                    "players": []
                }

            if player_id:
                rosters[roster_model.id]["players"].append(player_id)

        return [TeamRosterMapper.to_domain(
                data["model"],data["players"]
            )for data in rosters.values()]

    async def update(self, team_roster: TeamRoster) -> TeamRoster:
        result = await self._session.execute(
            select(TeamRosterModel).where(TeamRosterModel.id == team_roster.id)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"TeamRosterModel con id \"{team_roster.id}\" no encontrado.")

        model.captain = team_roster.captain
        model.updated_at = team_roster.updated_at

        await self._session.execute(
            delete(TeamRosterPlayerModel).where(TeamRosterPlayerModel.team_roster_id == team_roster.id)
        )

        for player_id in team_roster.players:
            self._session.add(
                TeamRosterPlayerModel(team_roster_id=team_roster.id,player_id=player_id)
            )

        await self._session.flush()
        await self._session.refresh(model)
        return TeamRosterMapper.to_domain(model, team_roster.players)

    async def delete(self, team_roster_id: str) -> None:
        result = await self._session.execute(
            select(TeamRosterModel).where(TeamRosterModel.id == team_roster_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()
