from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException
from src.user.domain.validate_user import Email, Password

@dataclass
class User:
    """
    Entidad de dominio Usuario.
    No tiene dependencias de frameworks externos.
    """
    id: str
    email: str
    password: str
    is_active: bool = True
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))

    def __post_init__(self):
        self.email = Email(self.email).value
        self.password = Password(self.password).value    

    @property
    def deactivate(self):
        self.is_active = False
        self._touch()

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)