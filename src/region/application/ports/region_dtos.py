from datetime import datetime
from pydantic import BaseModel, field_validator

from src.region.domain.region import RegionStatus, RegionType
from src.region.domain.validate_region import Country

class CreateRegionDTO(BaseModel):
    country: str
    type: RegionType

    @field_validator("country")
    @classmethod
    def country_must_be_valid(cls, v):
        return Country(v).value
        
    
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

class RegionResponseShortDTO(BaseModel):
    country: str
    type: RegionType

    model_config = {"from_attributes": True}

class RegionListResponseDTO(BaseModel):
    regions: list[RegionResponseDTO]
    total: int
    skip: int
    limit: int