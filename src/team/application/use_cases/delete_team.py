from src.team.domain.team_repository import TeamRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class DeleteTeamUseCase:
    def __init__(self, team_repository: TeamRepository):
        self._repo = team_repository

    async def execute(self, team_id: str) -> None:
        team = await self._repo.find_by_id(team_id)
        if not team:
            raise EntityNotFoundException("Team", team_id)

        await self._repo.delete(team_id)
