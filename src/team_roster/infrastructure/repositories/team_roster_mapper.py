from src.team_roster.domain.team_roster import TeamRoster
from src.team_roster.infrastructure.repositories.team_roster_model import TeamRosterModel


class TeamRosterMapper:
    """Convierte entre la entidad de dominio y el modelo de persistencia."""

    #players esta en el to_domain y no en el to_model ya que el modelo de persistencia no tiene la lista de players, sino que se obtiene a través de la relación con TeamRosterPlayerModel
    @staticmethod
    def to_domain(model: TeamRosterModel, players: list[str]) -> TeamRoster:
        return TeamRoster(
            id=model.id,
            team=model.team,
            captain=model.captain,
            players=players,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(team_roster: TeamRoster) -> TeamRosterModel:
        return TeamRosterModel(
            id=team_roster.id,
            team=team_roster.team,
            captain=team_roster.captain,
            created_at=team_roster.created_at,
            updated_at=team_roster.updated_at,
        )
