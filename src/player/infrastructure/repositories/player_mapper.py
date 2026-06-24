from src.player.domain.player import Player
from src.player.infrastructure.repositories.player_model import PlayerModel


class PlayerMapper:
    """Convierte entre la entidad de dominio y el modelo de persistencia."""

    @staticmethod
    def to_domain(model: PlayerModel) -> Player:
        return Player(
            id=model.id,
            user_id=model.user_id,
            username=model.username,
            full_name=model.full_name,
            country=model.country,
            date_of_birth=model.date_of_birth,
            main_game=model.main_game,
            platform=model.platform,
            status=model.status,
            bio=model.bio,
            avatar_url=model.avatar_url,
            total_wins=model.total_wins,
            total_losses=model.total_losses,
            total_earnings=model.total_earnings,
            created_at=model.created_at,
            updated_at=model.updated_at,
        )

    @staticmethod
    def to_model(player: Player) -> PlayerModel:
        return PlayerModel(
            id=player.id,
            user_id=player.user_id,
            username=player.username,
            full_name=player.full_name,
            country=player.country,
            date_of_birth=player.date_of_birth,
            main_game=player.main_game,
            platform=player.platform,
            status=player.status,
            bio=player.bio,
            avatar_url=player.avatar_url,
            total_wins=player.total_wins,
            total_losses=player.total_losses,
            total_earnings=player.total_earnings,
            created_at=player.created_at,
            updated_at=player.updated_at,
        )
