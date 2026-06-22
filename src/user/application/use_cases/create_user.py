from ulid import ULID

from src.user.application.ports.user_dtos import CreateUserDTO, UserResponseDTO
from src.user.domain.user import User
from src.user.domain.user_repository import UserRepository
from src.shared.exceptions.domain_exceptions import EntityAlreadyExistsException
from src.shared.config.security import hash_password

from src.shared.exceptions.domain_exceptions import InvalidValueException


class CreateUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self._repo = user_repository

    async def execute(self, dto: CreateUserDTO) -> UserResponseDTO:
        existing = await self._repo.find_by_email(dto.email)
        if existing:
            raise EntityAlreadyExistsException("User", dto.email)

        User._validate(dto.email, dto.password)

        user = User(
            id=str(ULID()),
            email=dto.email,
            password=hash_password(dto.password),
        )

        saved = await self._repo.save(user)

        return UserResponseDTO(
            id=saved.id,
            email=saved.email,
            is_active=saved.is_active,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
