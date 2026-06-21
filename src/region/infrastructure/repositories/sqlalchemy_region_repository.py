from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.region.domain.region import Region
from src.region.domain.region_repository import RegionRepository
from src.region.infrastructure.repositories.region_mapper import RegionMapper
from src.region.infrastructure.repositories.region_model import RegionModel

class SQLAlchemyRegionRepository(RegionRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, region: Region) -> Region:
        model = RegionMapper.to_model(region)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return RegionMapper.to_domain(model)

    async def find_by_id(self, region_id: str) -> Region | None:
        result = await self._session.execute(
            select(RegionModel).where(RegionModel.id == region_id)
        )
        model = result.scalar_one_or_none()
        return RegionMapper.to_domain(model) if model else None
    
    async def find_by_country(self, country: str) -> Region | None:
        result = await self._session.execute(
            select(RegionModel).where(RegionModel.country == country)
        )
        model = result.scalar_one_or_none()
        return RegionMapper.to_domain(model) if model else None

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Region]:
        result = await self._session.execute(
            select(RegionModel).offset(skip).limit(limit)
        )
        models = result.scalars().all()
        return [RegionMapper.to_domain(m) for m in models]

    async def update_by_id(self, region: Region) -> Region:
        result =await self._session.execute(
            select(RegionModel).where(RegionModel.id == region.id)
        )
        
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"RegionModel con id '{region.id}' no encontrado para actualizar.")
        
        model.status = region.status

        await self._session.flush()
        await self._session.refresh(model)
        return RegionMapper.to_domain(model)
    
    async def update_by_country(self, region: Region) -> Region:
        result = await self._session.execute(
            select(RegionModel).where(RegionModel.country == region.country)
        )
        
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"RegionModel con country '{region.country}' no encontrado para actualizar.")
        
        model.status = region.status

        await self._session.flush()
        await self._session.refresh(model)
        return RegionMapper.to_domain(model)

    async def delete_by_id(self, region_id: str) -> None:
        result = await self._session.execute(
            select(RegionModel).where(RegionModel.id == region_id)
        )
        model = result.scalar_one_or_none()

        if not model:
            raise ValueError(f"RegionModel con id '{region_id}' no encontrado para eliminar.")
        await self._session.delete(model)

    async def delete_by_country(self, country: str) -> None:
        result = await self._session.execute(
            select(RegionModel).where(RegionModel.country == country)
        )
        model = result.scalar_one_or_none()

        if not model:
            raise ValueError(f"RegionModel con country '{country}' no encontrado para eliminar.")
        await self._session.delete(model)