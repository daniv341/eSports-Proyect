from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.team_roster.application.ports.team_roster_dtos import PlayerToRosterDTO, TeamRosterResponseDTO
from src.team_roster.domain.team_roster import TeamRoster
from src.team_roster.domain.team_roster_repository import TeamRosterRepository

from src.player.domain.player_repository import PlayerRepository
from src.team.domain.team_repository import TeamRepository

from src.team_roster.application.services.team_roster_validator import _to_team_roster_response, _to_player_validator

class RemovePlayerFromRosterUseCase:
    def __init__(self, team_roster_repository: TeamRosterRepository, team_repository: TeamRepository, player_repository: PlayerRepository):
        self._repo = team_roster_repository
        self._repo_team = team_repository
        self._repo_player = player_repository

    async def execute(self,  team_roster_id: str, dto: PlayerToRosterDTO) -> TeamRosterResponseDTO:
        team_roster = await self._repo.find_by_id(team_roster_id)
        if not team_roster:
            raise EntityNotFoundException("TeamRoster", team_roster_id)
        
        player = await _to_player_validator(dto.player, self._repo_player)

        team_roster.remove_player(player.id)

        saved = await self._repo.update(team_roster)

        return await _to_team_roster_response(saved, self._repo_team, self._repo_player)