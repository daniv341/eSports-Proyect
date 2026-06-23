from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from src.game.domain.game import Game
from src.game.domain.game_repository import GameRepository
from src.game.infrastructure.repositories.game_mapper import GameMapper
from src.game.infrastructure.repositories.game_model import GameModel

#aqui deben estar las mismas funciones que estean en game_repository, de lo ontrario te lanzara error en el archivo dependencies.py

class SQLAlchemyGameRepository(GameRepository):
    """
    Adaptador de salida (driven adapter).
    Implementación concreta del repositorio usando SQLAlchemy + SQLModel.
    """

    # el repositorio recibe una sesión de base de datos asíncrona, que se inyecta desde fuera, esto para mantener la separación de capas y facilitar las pruebas unitarias.
    def __init__(self, session: AsyncSession):
        self._session = session

    # save guarda un juego en la bd
    async def save(self, game: Game) -> Game:
        # primero convierte el objeto de dominio a un modelo de bd
        model = GameMapper.to_model(game)
        # segundo agrega el modelo a la sesion, lo almacena hasta que se haga un commit, esto con la intencion de operar con el antes de guardarlo
        self._session.add(model)
        # tercero se hace un flush para enviar el modelo a la bd
        await self._session.flush()
        # cuarto se hace un refresh para actualizar el modelo con los datos de la bd
        await self._session.refresh(model)
        # por ultimo convierte el modelo a un objeto de dominio
        return GameMapper.to_domain(model)

    # find_by_id busca un juego por su id, si no lo encuentra devuelve None
    async def find_by_id(self, game_id: str) -> Game | None:
        # result espera el resultado de consultar si el juego existe en la bd
        result = await self._session.execute(
            select(GameModel).where(GameModel.id == game_id)
        )
        # model obtiene el primer resultado de la consulta, o None si no se encuentra
        model = result.scalar_one_or_none()
        # devuelve el juego convertido a dominio si se encuentra, o None si no se encuentra
        return GameMapper.to_domain(model) if model else None

    # find_by_id busca un juego por su titulo, si no lo encuentra devuelve None
    async def find_by_title(self, title: str) -> Game | None:
        # result espera el resultado de consultar si el juego existe en la bd por su titulo
        result = await self._session.execute(
            select(GameModel).where(GameModel.title == title)
        )
        # model obtiene el primer resultado de la consulta, o None si no se encuentra
        model = result.scalar_one_or_none()
        # devuelve el juego convertido a dominio si se encuentra, o None si no se encuentra
        return GameMapper.to_domain(model) if model else None

    # find_all busca todos los juegos en la bd, devuelve una lista de juegos
    async def find_all(self, skip: int = 0, limit: int = 20) -> list[Game]:
        # result espera el resultado de consultar todos los juegos en la bd
        result = await self._session.execute(
            select(GameModel).offset(skip).limit(limit)
        )
        # models obtiene todos los resultados de la consulta como una lista de modelos
        models = result.scalars().all()
        # devuelve una lista de juegos convertidos a dominio a partir de los modelos obtenidos de la consulta
        return [GameMapper.to_domain(m) for m in models]

    # update actualiza un juego en la bd por id
    async def update_by_id(self, game: Game) -> Game:
        # result espera el resultado de consultar si el juego existe en la bd
        result = await self._session.execute(
            select(GameModel).where(GameModel.id == game.id)
        )
        # model obtiene el primer resultado de la consulta, o None si no se encuentra
        model = result.scalar_one_or_none()
        # si no se encuentra el juego en la bd, se lanza esta excepción
        if not model:
            raise ValueError(f"GameModel con id '{game.id}' no encontrado para actualizar.")
        
        # esto se hace cuando ya existe el juego en la bd, entonces se actualizan los campos del modelo con los datos del juego, esto para mantener el mismo id y las fechas de creación y actualización, ya que estas se manejan por la bd
        # veras que es parecido a lo que esta en game_mapper
        model.release_date = game.release_date
        model.publisher = game.publisher
        model.platform = game.platform
        model.description = game.description
        model.status = game.status

        await self._session.flush()
        await self._session.refresh(model)
        return GameMapper.to_domain(model)
    
    # update actualiza un juego en la bd por titulo
    async def update_by_title(self, game: Game) -> Game:
        result = await self._session.execute(
            select(GameModel).where(GameModel.title == game.title)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"GameModel con id '{game.title}' no encontrado para actualizar.")
        
        model.release_date = game.release_date
        model.publisher = game.publisher
        model.platform = game.platform
        model.description = game.description
        model.status = game.status

        await self._session.flush()
        await self._session.refresh(model)
        return GameMapper.to_domain(model)
    
    # delete elimina un juego de la bd por id
    async def delete_by_id(self, game_id: str) -> None:
        # result espera el resultado de consultar si el juego existe en la bd
        result = await self._session.execute(
            select(GameModel).where(GameModel.id == game_id)
        )
        # model obtiene el primer resultado de la consulta, o None si no se encuentra
        model = result.scalar_one_or_none()
        # si no se encuentra el juego en la bd, se lanza esta excepción
        if not model:
            raise ValueError(f"GameModel con id '{game_id}' no encontrado para eliminar.")
        # elimina el modelo de la sesion, lo marca para eliminación hasta que se haga un commit
        await self._session.delete(model)

    # delete elimina un juego de la bd por titulo
    async def delete_by_title(self, game_title: str) -> None:
        result = await self._session.execute(
            select(GameModel).where(GameModel.title == game_title)
        )
        model = result.scalar_one_or_none()
        if not model:
            raise ValueError(f"GameModel con id '{game_title}' no encontrado para eliminar.")
        await self._session.delete(model)