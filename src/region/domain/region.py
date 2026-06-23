from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.region.domain.validate_region import Country

class RegionStatus(str, Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

class RegionType(str, Enum):
    NA = "NA"
    SA = "SA"
    WEST_ASIA = "ASIA"
    EAST_ASIA = "EAST_ASIA"
    AFRICA = "AFRICA"
    WEST_EUROPE = "WEST_EUROPE"
    EAST_EUROPE = "EAST_EUROPE"
    OCEANIA = "OCEANIA"

@dataclass
class Region:
    """
    Entidad de dominio Region.
    No tiene dependencias de frameworks externos.
    """
    id: str
    country: str
    type: RegionType = RegionType.NA
    status: RegionStatus = RegionStatus.ACTIVE
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self.country = Country(self.country).value

    @property
    def is_active(self) -> bool:
        return self.status == RegionStatus.ACTIVE
    
    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)