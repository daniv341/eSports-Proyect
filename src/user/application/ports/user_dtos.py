from datetime import datetime
from pydantic import BaseModel, EmailStr, field_validator

from src.user.domain.validate_user import Email, Password

from src.player.application.ports.player_dtos import PlayerResponseDTO


class CreateUserDTO(BaseModel):
    email: str
    password: str

    @field_validator("email")
    @classmethod
    def email_must_be_valid(cls, v):
        return Email(v).value

    @field_validator("password")
    @classmethod
    def password_must_be_valid(cls, v):
        return Password(v).value


class UpdateUserDTO(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None

    @field_validator("email")
    @classmethod
    def email_must_be_valid(cls, v):
        return Email(v).value

    @field_validator("password")
    @classmethod
    def password_must_be_valid(cls, v):
        return Password(v).value


class UserResponseDTO(BaseModel):
    id: str
    email: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class UserWithPlayerResponseDTO(BaseModel):
    id: str
    player: PlayerResponseDTO
    is_active: bool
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
