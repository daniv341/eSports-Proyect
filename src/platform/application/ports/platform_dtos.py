from datetime import datetime
from pydantic import BaseModel

from src.platform.domain.platform import Console, PlatformStatus


class CreatePlatformDTO(BaseModel):
    console: Console
    status: PlatformStatus


class UpdatePlatformDTO(BaseModel):
    status: PlatformStatus | None = None


class PlatformResponseDTO(BaseModel):
    id: str
    console: Console
    status: PlatformStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class PlatformResponseShortDTO(BaseModel):
    console: Console

    model_config = {"from_attributes": True}


class PlatformListResponseDTO(BaseModel):
    platforms: list[PlatformResponseDTO]
    total: int
    skip: int
    limit: int
