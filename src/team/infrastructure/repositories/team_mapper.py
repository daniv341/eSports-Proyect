from src.team.domain.team import Team
from src.team.infrastructure.repositories.team_model import TeamModel


class TeamMapper:
    """Convierte entre la entidad de dominio y el modelo de persistencia."""

    @staticmethod
    def to_domain(model: TeamModel) -> Team:
        return Team(
            id=model.id,
            name=model.name,
            country=model.country,
            tag=model.tag,
            logo_url=model.logo_url,
            status=model.status,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(team: Team) -> TeamModel:
        return TeamModel(
            id=team.id,
            name=team.name,
            country=team.country,
            tag=team.tag,
            logo_url=team.logo_url,
            status=team.status,
            created_at=team.created_at,
            updated_at=team.updated_at,
        )
