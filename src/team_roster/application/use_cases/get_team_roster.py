from src.team_roster.application.ports.team_roster_dtos import TeamRosterResponseDTO, TeamRosterListResponseDTO
from src.team_roster.domain.team_roster_repository import TeamRosterRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.player.domain.player_repository import PlayerRepository
from src.team.domain.team_repository import TeamRepository

from src.player.application.ports.player_dtos import PlayerResponseShortDTO
from src.team.application.ports.team_dtos import TeamResponseShortDTO

from src.team_roster.application.services.team_roster_validator import _to_team_roster_response, _to_team_roster_validator

class GetTeamRosterUseCase:
    def __init__(self, team_roster_repository: TeamRosterRepository, team_repository: TeamRepository, player_repository: PlayerRepository):
        self._repo = team_roster_repository
        self._repo_team = team_repository
        self._repo_player = player_repository

    async def execute_by_id(self, team_roster_id: str) -> TeamRosterResponseDTO:
        team_roster = await self._repo.find_by_id(team_roster_id)
        if not team_roster:
            raise EntityNotFoundException("TeamRoster", team_roster_id)

        team, captain, players = await _to_team_roster_validator(team_roster, self._repo_team, self._repo_player)

        return TeamRosterResponseDTO(
            id= team_roster.id,
            team = TeamResponseShortDTO(
                name = team.name,
                tag = team.tag  
            ),
            captain=PlayerResponseShortDTO(
                username= captain.username
            ),
            players=[PlayerResponseShortDTO(
                username= player.username
            )for player in players],
            created_at=team_roster.created_at,
            updated_at=team_roster.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> TeamRosterListResponseDTO:
        team_rosters = await self._repo.find_all(skip=skip, limit=limit)

        team_rosters_dtos = [
            await _to_team_roster_response(t, self._repo_team, self._repo_player)
            for t in team_rosters
        ]

        return TeamRosterListResponseDTO(
            team_rosters=team_rosters_dtos,
            total=len(team_rosters_dtos),
            skip=skip,
            limit=limit,
        )
