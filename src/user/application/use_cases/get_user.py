from src.user.application.ports.user_dtos import UserResponseDTO, UserWithPlayerResponseDTO, UserListResponseDTO
from src.user.domain.user_repository import UserRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class GetUserUseCase:
    def __init__(self, user_repository: UserRepository):
        self._repo = user_repository

    async def execute_by_id(self, user_id: str) -> UserResponseDTO:
        user = await self._repo.find_by_id(user_id)
        if not user:
            raise EntityNotFoundException("User", user_id)

        return UserResponseDTO(
            id=user.id,
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
    
    
    async def execute_by_email(self, email: str) -> UserResponseDTO:
        user = await self._repo.find_by_email(email)
        if not user:
            raise EntityNotFoundException("User", email)

        return UserResponseDTO(
            id=user.id,
            email=user.email,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> UserListResponseDTO:
        users = await self._repo.find_all(skip=skip, limit=limit)

        user_dtos = [
            UserResponseDTO(
                id=u.id,
                email=u.email,
                is_active=u.is_active,
                created_at=u.created_at,
                updated_at=u.updated_at,
            )
            for u in users
        ]

        return UserListResponseDTO(
            users=user_dtos,
            total=len(user_dtos),
            skip=skip,
            limit=limit,
        )
