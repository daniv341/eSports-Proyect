from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator


class CreateUserDTO(BaseModel):
    email: str
    password: str

    @field_validator("email")
    @classmethod
    def email_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 5:
            raise ValueError("El email debe tener al menos 5 caracteres.")
        if v.count("@") != 1:
            raise ValueError("El email no tiene un formato válido.")
        return v
    
    @field_validator("password")
    @classmethod
    def password_must_be_valid(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres.")
        if not any(c.isupper() for c in v):
            raise ValueError("La contraseña debe contener al menos una letra mayúscula.")
        if not any(c.islower() for c in v):
            raise ValueError("La contraseña debe contener al menos una letra minúscula.")
        if not any(c.isdigit() for c in v):
            raise ValueError("La contraseña debe contener al menos un número.")
        return v


class UpdateUserDTO(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None

    @field_validator("email")
    @classmethod
    def email_must_be_valid(cls, v: str) -> str:
        v = v.strip()
        if len(v) < 5:
            raise ValueError("El email debe tener al menos 5 caracteres.")
        if v.count("@") != 1:
            raise ValueError("El email no tiene un formato válido.")
        return v
    
    @field_validator("password")
    @classmethod
    def password_must_be_valid(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres.")
        if not any(c.isupper() for c in v):
            raise ValueError("La contraseña debe contener al menos una letra mayúscula.")
        if not any(c.islower() for c in v):
            raise ValueError("La contraseña debe contener al menos una letra minúscula.")
        if not any(c.isdigit() for c in v):
            raise ValueError("La contraseña debe contener al menos un número.")
        return v


class UserResponseDTO(BaseModel):
    id: str
    email: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


# este DTO es para el inicio de sesion, es decir, para recibir el email y la contraseña del usuario que quiere iniciar sesion
class LoginDTO(BaseModel):
    email: EmailStr
    password: str


# este DTO es para la respuesta del inicio de sesion(LoginDTO), que incluye el token de acceso
class TokenResponseDTO(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserListResponseDTO(BaseModel):
    users: list[UserResponseDTO]
    total: int
    skip: int
    limit: int
