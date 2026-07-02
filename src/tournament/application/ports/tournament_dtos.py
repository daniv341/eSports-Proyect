from datetime import datetime
from pydantic import BaseModel, field_validator, ConfigDict

from src.tournament.domain.validate_tournament import Name, Organizer, PrizePool
from src.tournament.domain.tournament import TournamentStatus

from src.game.application.ports.game_dtos import GameResponseShortDTO

class CreateTournamentDTO(BaseModel):
    name: str
    game: str
    description: str | None = None
    organizer: str
    start_date: datetime
    end_date: datetime
    prize_pool: float

    @field_validator("name")
    @classmethod
    def name_must_not_be_empty(cls, v):
        return Name(v).value
    
    @field_validator("organizer")
    @classmethod
    def organizer_must_not_be_empty(cls, v):
        return Organizer(v).value
    
    @field_validator("prize_pool")
    @classmethod
    def prize_pool_amount_cannot_be_negative(cls, v):
        return PrizePool(v).value


class UpdateTournamentDTO(BaseModel):
    status: TournamentStatus | None = None
    description: str | None = None
    start_date: datetime | None = None
    end_date: datetime | None = None
    prize_pool: float | None = None

    @field_validator("prize_pool")
    @classmethod
    def prize_pool_amount_cannot_be_negative(cls, v):
        return PrizePool(v).value


class TournamentResponseDTO(BaseModel):
    id: str
    name: str
    game: GameResponseShortDTO
    status: TournamentStatus
    description: str | None
    organizer: str
    created_at: datetime
    updated_at: datetime
    prize_pool: float

    model_config = {"from_attributes": True}


class TournamentListResponseDTO(BaseModel):
    tournaments: list[TournamentResponseDTO]
    total: int
    skip: int
    limit: int
