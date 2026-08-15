from src.team_roster.domain.team_roster import TeamRoster
from src.team_roster.domain.team_roster_repository import TeamRosterRepository
from src.team_roster.application.ports.team_roster_dtos import TeamRosterResponseDTO
from src.shared.exceptions.domain_exceptions import (
    EntityNotFoundException,
    EntityAlreadyExistsException,
)

from src.player.domain.player_repository import PlayerRepository
from src.team.domain.team_repository import TeamRepository

from src.player.application.ports.player_dtos import PlayerResponseShortDTO
from src.team.application.ports.team_dtos import TeamResponseShortDTO

from src.player.domain.player import Player
from src.team.domain.team import Team

async def _to_player_validator(player: Player, player_repository: PlayerRepository) -> Player:

    player = await player_repository.find_by_id(player)
    if not player:
            raise EntityNotFoundException("Player", player)
    
    return player

async def _to_team_roster_validator(team_roster: TeamRoster, team_repository: TeamRepository, player_repository: PlayerRepository) -> tuple[Team, Player | None, list[Player]]:

    team = await team_repository.find_by_id(team_roster.team)
    if not team:
        raise EntityNotFoundException("Team", team_roster.team)

    captain = await player_repository.find_by_id(team_roster.captain)
    if not captain:
        raise EntityNotFoundException("Captain", team_roster.captain)

    validated_players = []

    for p in team_roster.players:
        player = await player_repository.find_by_id(p)
        if not player:
            raise EntityNotFoundException("Player", p)
        
        validated_players.append(player)

    return team, captain, validated_players


async def _to_team_roster_response(team_roster: TeamRoster, team_repository: TeamRepository, player_repository: PlayerRepository) -> TeamRosterResponseDTO:

    team = await team_repository.find_by_id(team_roster.team)
    if not team:
        raise EntityNotFoundException("Team", team_roster.team)

    captain = await player_repository.find_by_id(team_roster.captain)
    if not captain:
        raise EntityNotFoundException("Captain", team_roster.captain)

    validated_players = []

    for p in team_roster.players:
        player = await player_repository.find_by_id(p)
        if not player:
            raise EntityNotFoundException("Player", p)
        
        validated_players.append(player)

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
        )for player in validated_players],
        created_at=team_roster.created_at,
        updated_at=team_roster.updated_at,
    )
