from datetime import datetime
from pydantic import BaseModel, field_validator

from src.player.domain.player import GamePlatform, PlayerStatus


class CreatePlayerDTO(BaseModel):
    username: str
    full_name: str
    country: str
    date_of_birth: datetime
    main_game: str
    platform: GamePlatform
    bio: str | None = None
    avatar_url: str | None = None

    @field_validator("username")
    @classmethod
    def username_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 3:
            raise ValueError("El username debe tener al menos 3 caracteres.")
        if len(v) > 30:
            raise ValueError("El username no puede superar 30 caracteres.")
        return v
    
    @field_validator("full_name")
    @classmethod
    def full_name_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 1:
            raise ValueError("El nombre completo debe tener al menos 2 caracteres.")
        if len(v) > 100:
            raise ValueError("El nombre completo no puede superar 100 caracteres.")
        return v


class UpdatePlayerDTO(BaseModel):
    full_name: str | None = None
    country: str | None = None
    main_game: str | None = None
    platform: GamePlatform | None = None
    bio: str | None = None
    avatar_url: str | None = None
    
    @field_validator("full_name")
    @classmethod
    def full_name_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 1:
            raise ValueError("El nombre completo debe tener al menos 2 caracteres.")
        if len(v) > 100:
            raise ValueError("El nombre completo no puede superar 100 caracteres.")
        return v


class PlayerResponseDTO(BaseModel):
    id: str
    username: str
    full_name: str
    country: str
    date_of_birth: datetime
    main_game: str
    platform: GamePlatform
    status: PlayerStatus
    bio: str | None
    avatar_url: str | None
    total_wins: int
    total_losses: int
    total_earnings: float
    win_rate: float
    created_at: datetime
    updated_at: datetime
    
    model_config = {"from_attributes": True}

class PlayerListResponseDTO(BaseModel):
    players: list[PlayerResponseDTO]
    total: int
    skip: int
    limit: int
