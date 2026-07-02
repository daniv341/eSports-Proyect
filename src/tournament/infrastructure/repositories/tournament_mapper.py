from src.tournament.domain.tournament import Tournament
from src.tournament.infrastructure.repositories.tournament_model import TournamentModel


class TournamentMapper:
    """Convierte entre la entidad de dominio y el modelo de persistencia."""

    @staticmethod
    def to_domain(model: TournamentModel) -> Tournament:
        return Tournament(
            id=model.id,
            name=model.name,
            game=model.game,
            status=model.status,
            description=model.description,
            organizer=model.organizer,
            start_date=model.start_date,
            end_date=model.end_date,
            prize_pool=model.prize_pool,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(tournament: Tournament) -> TournamentModel:
        return TournamentModel(
            id=tournament.id,
            name=tournament.name,
            game=tournament.game,
            status=tournament.status,
            description=tournament.description,
            organizer=tournament.organizer,
            start_date=tournament.start_date,
            end_date=tournament.end_date,
            prize_pool=tournament.prize_pool,
            created_at=tournament.created_at,
            updated_at=tournament.updated_at,
        )
