from datetime import datetime
from pydantic import BaseModel

from src.team.domain.team import TeamStatus

from src.region.application.ports.region_dtos import RegionResponseShortDTO

class CreateTeamDTO(BaseModel):
    name: str
    country: str
    tag: str | None = None
    logo_url: str | None = None


class UpdateTeamDTO(BaseModel):
    name: str | None = None
    country: str | None = None
    tag: str | None = None
    logo_url: str | None = None
    status: TeamStatus


class TeamResponseDTO(BaseModel):
    id: str
    name: str
    country: RegionResponseShortDTO
    tag: str | None = None
    logo_url: str | None = None
    status: TeamStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class TeamResponseShortDTO(BaseModel):
    name: str
    tag: str | None = None

    model_config = {"from_attributes": True}


class TeamListResponseDTO(BaseModel):
    teams: list[TeamResponseDTO]
    total: int
    skip: int
    limit: int
