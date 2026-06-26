from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.platform.domain.platform import Platform
from src.platform.domain.platform_repository import PlatformRepository
from src.platform.infrastructure.repositories.platform_mapper import PlatformMapper
from src.platform.infrastructure.repositories.platform_model import PlatformModel


class SQLAlchemyPlatformRepository(PlatformRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, platform: Platform) -> Platform:
        model = PlatformMapper.to_model(platform)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return PlatformMapper.to_domain(model)

    async def find_by_id(self, platform_id: str) -> Platform | None:
        result = await self._session.execute(
            select(PlatformModel).where(PlatformModel.id == platform_id)
        )
        model = result.scalar_one_or_none()
        return PlatformMapper.to_domain(model) if model else None
    
    async def find_by_console(self, console: str) -> Platform | None:
        result = await self._session.execute(
            select(PlatformModel).where(PlatformModel.console == console)
        )
        model = result.scalar_one_or_none()
        return PlatformMapper.to_domain(model) if model else None

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Platform]:
        result = await self._session.execute(
            select(PlatformModel).offset(skip).limit(limit)
        )
        models = result.scalars().all()
        return [PlatformMapper.to_domain(m) for m in models]

    async def update(self, platform: Platform) -> Platform:
        result = await self._session.execute(
            select(PlatformModel).where(PlatformModel.id == platform.id)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"PlatformModel con id '{platform.id}' no encontrado para actualizar.")

        model.status = platform.status

        await self._session.flush()
        await self._session.refresh(model)
        return PlatformMapper.to_domain(model)

    async def delete(self, platform_id: str) -> None:
        result = await self._session.execute(
            select(PlatformModel).where(PlatformModel.id == platform_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()
