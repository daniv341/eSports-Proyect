from datetime import datetime
from pydantic import BaseModel, field_validator

from src.player.domain.player import PlayerStatus
from src.player.domain.validate_player import UserID, Username, FullName

from src.game.application.ports.game_dtos import GameResponseShortDTO
from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO
from src.region.application.ports.region_dtos import RegionResponseShortDTO

class CreatePlayerDTO(BaseModel):
    user_id: str
    username: str
    full_name: str
    country: str
    date_of_birth: datetime
    game: str
    platform: str
    bio: str | None = None
    avatar_url: str | None = None

    @field_validator("username")
    @classmethod
    def username_must_be_valid(cls, v):
        return Username(v).value
    
    @field_validator("full_name")
    @classmethod
    def full_name_must_be_valid(cls, v):
        return FullName(v).value
    
    @field_validator("user_id")
    @classmethod
    def user_id_must_be_valid(cls, v):
        return UserID(v).value


class UpdatePlayerDTO(BaseModel):
    full_name: str | None = None
    country: str | None = None
    game: str | None = None
    platform: str | None = None
    status: PlayerStatus | None = None
    bio: str | None = None
    avatar_url: str | None = None
    
    @field_validator("full_name")
    @classmethod
    def full_name_must_be_valid(cls, v):
        return FullName(v).value


class PlayerResponseDTO(BaseModel):
    id: str
    user_id: str
    username: str
    full_name: str
    country: RegionResponseShortDTO
    date_of_birth: datetime
    game: GameResponseShortDTO
    platform: PlatformResponseShortDTO
    status: PlayerStatus
    bio: str | None
    avatar_url: str | None
    created_at: datetime
    updated_at: datetime
    
    model_config = {"from_attributes": True}

class PlayerResponseShortDTO(BaseModel):
    username: str

    model_config = {"from_attributes": True}

class PlayerListResponseDTO(BaseModel):
    players: list[PlayerResponseDTO]
    total: int
    skip: int
    limit: int
