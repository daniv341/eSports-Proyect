from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum

from src.shared.exceptions.domain_exceptions import InvalidValueException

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

    #si por alguna razon vuelves a usar esta funcion, recuerda descomentar esta funcion y poner self. delante de email y password, ademas de eliminar el decorador de staticmethod y eliminar el __post_init__ de abajo
    def __post_init__(self):
        self._validate()

    def _validate(self):
        if not self.email or len(self.email.strip()) < 5:
            raise InvalidValueException("El email debe tener al menos 5 caracteres.")
        if "@" not in self.email:
            raise InvalidValueException("El email no tiene un formato válido.")
        if not self.password or len(self.password) < 8:
            raise InvalidValueException("debe tener al menos 8 caracteres")
        # el primero busca mayusculas, el segundo minusculas y el tercero numeros, si no encuentra alguno de estos casos lanza la excepcion
        if not any(c.isupper() for c in self.password):
            raise InvalidValueException("La contraseña debe contener al menos una letra mayúscula.")
        if not any(c.islower() for c in self.password):
            raise InvalidValueException("La contraseña debe contener al menos una letra minúscula.")
        if not any(c.isdigit() for c in self.password):
            raise InvalidValueException("La contraseña debe contener al menos un número.")
        

    @property
    def deactivate(self):
        self.is_active = False
        self._touch()

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)