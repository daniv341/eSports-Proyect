from src.game.domain.game import Game
from src.game.infrastructure.repositories.game_model import GameModel

class GameMapper:
    """
    se encarga de traducir entre la entidad de dominio y el modelo de bd, es decir, entre Game y GameModel, esto para que si se cambia la bd no afecte la logica de negocio y viceversa, ademas de mantener el principio de separacion de capas.
    sirve para crear un nuevo modelo a partir del juego
    """

    # to_domain convierte un GameModel a un Game, es decir, de la capa de infraestructura a la capa de dominio
    @staticmethod
    def to_domain(model: GameModel) -> Game:
        return Game(
            id=model.id,
            title=model.title,
            genre=model.genre,
            platform=model.platform,
            release_date=model.release_date,
            publisher=model.publisher,
            developer=model.developer,
            status=model.status,
            description=model.description,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    # to_model convierte un Game a un GameModel, es decir, de la capa de dominio a la capa de infraestructura
    @staticmethod
    def to_model(game: Game) -> GameModel:
        return GameModel(
            id=game.id,
            title=game.title,
            genre=game.genre,
            platform=game.platform,
            release_date=game.release_date,
            publisher=game.publisher,
            developer=game.developer,
            status=game.status,
            description=game.description,
            created_at=game.created_at,
            updated_at=game.updated_at,
        )
