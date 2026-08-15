from datetime import datetime
from pydantic import BaseModel

from src.player.application.ports.player_dtos import PlayerResponseShortDTO
from src.team.application.ports.team_dtos import TeamResponseShortDTO

class CreateTeamRosterDTO(BaseModel):
    team: str
    captain: str | None
    players: list[str]

class PlayerToRosterDTO(BaseModel):
    player: str

class SetCaptainDTO(BaseModel):
    captain: str 

class TeamRosterResponseDTO(BaseModel):
    id: str
    team: TeamResponseShortDTO
    captain: PlayerResponseShortDTO
    players: list[PlayerResponseShortDTO] 
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class TeamRosterListResponseDTO(BaseModel):
    team_rosters: list[TeamRosterResponseDTO]
    total: int
    skip: int
    limit: int
