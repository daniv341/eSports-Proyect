from src.team_roster.domain.team_roster_repository import TeamRosterRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class DeleteTeamRosterUseCase:
    def __init__(self, team_roster_repository: TeamRosterRepository):
        self._repo = team_roster_repository

    async def execute(self, team_roster_id: str) -> None:
        team_roster = await self._repo.find_by_id(team_roster_id)
        if not team_roster:
            raise EntityNotFoundException("TeamRoster", team_roster_id)

        await self._repo.delete(team_roster_id)
