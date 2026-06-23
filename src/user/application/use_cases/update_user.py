from src.user.application.ports.user_dtos import UpdateUserDTO, UserResponseDTO
from src.user.domain.user_repository import UserRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException, EntityAlreadyExistsException
from src.shared.config.security import hash_password


class UpdateUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self._repo = user_repository

    async def execute(self, user_id: str, dto: UpdateUserDTO) -> UserResponseDTO:
        user = await self._repo.find_by_id(user_id)
        if not user:
            raise EntityNotFoundException("User", user_id)
        
        existing = await self._repo.find_by_email(dto.email)
        if existing:
            raise EntityAlreadyExistsException("User", "email", dto.email)

        if dto.email is not None:
            user.email = dto.email
        if dto.password is not None:
            user.password = hash_password(dto.password)  # hashear el nuevo password
        if dto.is_active is not None:
            user.is_active = dto.is_active

        user._touch()
        updated = await self._repo.update(user)

        return UserResponseDTO(
            id=updated.id,
            email=updated.email,
            is_active=updated.is_active,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
