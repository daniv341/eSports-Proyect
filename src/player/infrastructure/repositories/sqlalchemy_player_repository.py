from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.player.domain.player import Player
from src.player.domain.player_repository import PlayerRepository
from src.player.infrastructure.repositories.player_mapper import PlayerMapper
from src.player.infrastructure.repositories.player_model import PlayerModel


class SQLAlchemyPlayerRepository(PlayerRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    def __init__(self, session: AsyncSession):
        self._session = session

    async def save(self, player: Player) -> Player:
        model = PlayerMapper.to_model(player)
        self._session.add(model)
        await self._session.flush()
        await self._session.refresh(model)
        return PlayerMapper.to_domain(model)

    async def find_by_id(self, player_id: str) -> Player | None:
        result = await self._session.execute(
            select(PlayerModel).where(PlayerModel.id == player_id)
        )
        model = result.scalar_one_or_none()
        return PlayerMapper.to_domain(model) if model else None

    async def find_by_username(self, username: str) -> Player | None:
        result = await self._session.execute(
            select(PlayerModel).where(PlayerModel.username == username)
        )
        model = result.scalar_one_or_none()
        return PlayerMapper.to_domain(model) if model else None

    async def find_by_email(self, email: str) -> Player | None:
        result = await self._session.execute(
            select(PlayerModel).where(PlayerModel.email == email)
        )
        model = result.scalar_one_or_none()
        return PlayerMapper.to_domain(model) if model else None

    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Player]:
        result = await self._session.execute(
            select(PlayerModel).offset(skip).limit(limit)
        )
        models = result.scalars().all()
        return [PlayerMapper.to_domain(m) for m in models]

    async def update(self, player: Player) -> Player:
        result = await self._session.execute(
            select(PlayerModel).where(PlayerModel.id == player.id)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"PlayerModel con id '{player.id}' no encontrado para actualizar.")

        
        model.email = player.email
        model.full_name = player.full_name
        model.country = player.country
        model.date_of_birth = player.date_of_birth
        model.main_game = player.main_game
        model.platform = player.platform
        model.status = player.status
        model.username = player.username
        model.bio = player.bio
        model.avatar_url = player.avatar_url
        model.total_wins = player.total_wins
        model.total_losses = player.total_losses
        model.total_earnings = player.total_earnings
        model.updated_at = player.updated_at

        await self._session.flush()
        await self._session.refresh(model)
        return PlayerMapper.to_domain(model)

    async def delete(self, player_id: str) -> None:
        result = await self._session.execute(
            select(PlayerModel).where(PlayerModel.id == player_id)
        )
        model = result.scalar_one_or_none()
        if model:
            await self._session.delete(model)
            await self._session.flush()
