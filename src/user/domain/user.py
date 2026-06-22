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
    #def __post_init__(self):
    #    self._validate()

    @staticmethod
    def _validate(email: str, password: str):
        if "@" not in email:
            raise InvalidValueException("El email no tiene un formato válido.")
        if not password or len(password) < 8:
            raise InvalidValueException("debe tener al menos 8 caracteres")
        # el primero busca mayusculas, el segundo minusculas y el tercero numeros, si no encuentra alguno de estos casos lanza la excepcion
        if password and (not any(c.isupper() for c in password) or not any(c.islower() for c in password) or not any(c.isdigit() for c in password)):
            raise InvalidValueException("password debe contener al menos una letra mayúscula, una letra minúscula y un número")
        
    def __post_init__(self):
        User._validate(self.email, self.password)

    @property
    def deactivate(self):
        self.is_active = False
        self._touch()

    def _touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)