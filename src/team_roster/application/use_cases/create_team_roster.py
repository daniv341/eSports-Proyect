from ulid import ULID

from src.shared.exceptions.domain_exceptions import InvalidValueException

from src.team_roster.application.ports.team_roster_dtos import CreateTeamRosterDTO, TeamRosterResponseDTO
from src.team_roster.domain.team_roster import TeamRoster
from src.team_roster.domain.team_roster_repository import TeamRosterRepository

from src.player.domain.player_repository import PlayerRepository
from src.team.domain.team_repository import TeamRepository

from src.player.application.ports.player_dtos import PlayerResponseShortDTO
from src.team.application.ports.team_dtos import TeamResponseShortDTO

from src.team_roster.application.services.team_roster_validator import _to_team_roster_validator

class CreateTeamRosterUseCase:
    def __init__(self, team_roster_repository: TeamRosterRepository, team_repository: TeamRepository, player_repository: PlayerRepository):
        self._repo = team_roster_repository
        self._repo_team = team_repository
        self._repo_player = player_repository

    async def execute(self, dto: CreateTeamRosterDTO) -> TeamRosterResponseDTO:
        if dto.captain not in dto.players:
            raise InvalidValueException("el captain elegido no esta en el roster")
        
        team, captain, players = await _to_team_roster_validator(dto, self._repo_team, self._repo_player)

        team_roster = TeamRoster(
            id=str(ULID()),
            team=dto.team,
            captain=dto.captain,
            players=dto.players
        )

        saved = await self._repo.save(team_roster)

        return TeamRosterResponseDTO(
            id= saved.id,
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
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
