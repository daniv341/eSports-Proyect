from datetime import datetime
from pydantic import BaseModel, field_validator

from src.region.domain.region import RegionStatus, RegionType

class CreateRegionDTO(BaseModel):
    country: str
    type: RegionType
    status: RegionStatus

    @field_validator("country")
    @classmethod
    def country_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 2:
            raise ValueError("El nombre de la region debe tener al menos 2 caracteres.")
        if len(v) > 50:
            raise ValueError("El nombre de la region no puede superar 50 caracteres.")
        return v
    
class UpdateRegionDTO(BaseModel):
    status: RegionStatus | None = None

class RegionResponseDTO(BaseModel):
    id: str
    country: str
    type: RegionType
    status: RegionStatus
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}

class RegionListResponseDTO(BaseModel):
    regions: list[RegionResponseDTO]
    total: int
    skip: int
    limit: int