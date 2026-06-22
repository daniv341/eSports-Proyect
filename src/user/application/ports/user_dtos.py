from datetime import datetime
from pydantic import BaseModel, EmailStr


class CreateUserDTO(BaseModel):
    email: str
    password: str


class UpdateUserDTO(BaseModel):
    email: EmailStr | None = None
    password: str | None = None
    is_active: bool | None = None


class UserResponseDTO(BaseModel):
    id: str
    email: str
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class LoginDTO(BaseModel):
    email: EmailStr
    password: str


class TokenResponseDTO(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserListResponseDTO(BaseModel):
    users: list[UserResponseDTO]
    total: int
    skip: int
    limit: int
