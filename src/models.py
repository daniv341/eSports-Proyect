# alembic/models.py
#
# Registro central de modelos ORM.
# Alembic necesita que todos los modelos estén importados en memoria
# para poder comparar el estado actual de la BD con el código
# y generar las migraciones correctas con --autogenerate.
#
# REGLA: cada vez que crees una nueva entidad, agregá su modelo aquí.

from src.player.infrastructure.repositories.player_model import PlayerModel          # noqa: F401
from src.game.infrastructure.repositories.game_model import GameModel                # noqa: F401
from src.region.infrastructure.repositories.region_model import RegionModel              # noqa: F401
from src.platform.infrastructure.repositories.platform_model import PlatformModel          # noqa: F401
from src.user.infrastructure.repositories.user_model import UserModel                    # noqa: F401
from src.tournament.infrastructure.repositories.tournament_model import TournamentModel                    # noqa: F401
from src.team.infrastructure.repositories.team_model import TeamModel                    # noqa: F401
from src.team_roster.infrastructure.repositories.team_roster_model import TeamRosterModel                    # noqa: F401
from src.team_roster.infrastructure.repositories.team_roster_player_model import TeamRosterPlayerModel                    # noqa: F401
#from src.team.infrastructure.repositories.team_model import TeamModel                # noqa: F401
#from src.notification.infrastructure.repositories.notification_model import NotificationModel  # noqa: F401

# Próximas entidades (descomentá cuando las crees):
# from src.tournament.infrastructure.repositories.tournament_model import TournamentModel  # noqa: F401
# from src.match.infrastructure.repositories.match_model import MatchModel                 # noqa: F401
