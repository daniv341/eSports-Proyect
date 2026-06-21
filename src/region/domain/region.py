from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException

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
        self._validate()

    def _validate(self):
        if not self.country or len(self.country.strip()) < 2:
            raise InvalidValueException("El nombre de la region debe tener al menos 3 caracteres.")
        
# Comportamientos de Dominio

    def inactive(self) -> None:
        self.status = RegionStatus.INACTIVE
        self.updated_at = datetime.now(timezone.utc)

    def active(self) -> None:
        self.status = RegionStatus.ACTIVE
        self.updated_at = datetime.now(timezone.utc)

    @property
    def is_active(self) -> bool:
        return self.status == RegionStatus.ACTIVE
    
    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)