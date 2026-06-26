from datetime import datetime
from pydantic import BaseModel, field_validator, ConfigDict

from src.game.domain.game import Genres, GameStatus
from src.game.domain.validate_game import Title, Publisher

from src.platform.application.ports.platform_dtos import PlatformResponseShortDTO

# define que atributos se crearan cuando se cree un juego, es decir que se necesita para crearlo, los demas se crearan por detras
class CreateGameDTO(BaseModel):
    model_config = ConfigDict(extra="forbid") # esto lanza un error 422 si se mandan campos que no van en el dto(ejemplo active)
    title: str
    genre: Genres
    release_date: datetime
    publisher: str
    platform: str
    developer: str | None = None
    description: str | None = None

    #validaciones del titulo a la hora de crearlo
    @field_validator("title")
    @classmethod
    def title_must_be_valid(cls, v: str) -> str:
        return Title(v).value
    
    #validaciones del editor a la hora de crearlo
    @field_validator("publisher")
    @classmethod
    def publisher_must_be_valid(cls, v: str) -> str:
        return Publisher(v).value
    
# define que atributos se pueden actualizar de un juego
class UpdateGameDTO(BaseModel):
    #genre: Genres | None = None el genero no se puede cambiar, es un ejemplo
    platform: str | None = None
    release_date: datetime | None = None
    publisher: str | None = None
    description: str | None = None
    status: GameStatus | None = None

    @field_validator("publisher")
    @classmethod
    def publisher_must_be_valid(cls, v: str) -> str:
        return Publisher(v).value
    

class GameResponseDTO(BaseModel):
    id: str
    title: str
    genre: Genres
    platform: PlatformResponseShortDTO
    release_date: datetime
    publisher: str
    developer: str | None
    status: GameStatus
    description: str | None
    created_at: datetime
    updated_at: datetime

    # nose, investigar
    model_config = {"from_attributes": True}

class GameResponseShortDTO(BaseModel):
    title: str
    genre: Genres

    # nose, investigar
    model_config = {"from_attributes": True}

# define la lista de jugadores, incluyendo datos de paginacion
class GameListResponseDTO(BaseModel):
    games: list[GameResponseDTO]
    total: int
    skip: int
    limit: int