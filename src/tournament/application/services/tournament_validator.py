from src.tournament.domain.tournament import Tournament
from src.tournament.domain.tournament_repository import TournamentRepository
from src.tournament.application.ports.tournament_dtos import TournamentResponseDTO
from src.shared.exceptions.domain_exceptions import (
    EntityNotFoundException,
    EntityAlreadyExistsException,
)

from src.game.domain.game import Game
from src.game.domain.game_repository import GameRepository
from src.game.application.ports.game_dtos import GameResponseShortDTO

async def _to_tournament_unicity(tournament: Tournament, tournament_repository: TournamentRepository) -> None:
    existing_name = await tournament_repository.find_by_name(tournament.name)
    if existing_name:
        raise EntityAlreadyExistsException("Tournament", "name", tournament.name)

    return None

async def _to_tournament_validator(tournament: Tournament, game_repository: GameRepository) -> Game | None:
    game = await game_repository.find_by_id(tournament.game)

    if not game:
        raise EntityNotFoundException("Game", tournament.game)

    return game


async def _to_update_tournament_validator(
    tournament: Tournament,
    # TODO: agregar los repositorios de FKs actualizables como parámetros.
    # Generalmente son los mismos que _to_tournament_validator, excepto los campos
    # que no se pueden cambiar en un update (ej: user_id, owner_id).
) -> None:
    """
    Igual que _to_tournament_validator pero aplicado al flujo de actualización.
    Solo valida las FKs que se permiten modificar.

    TODO: agregar verificaciones para cada FK que sea editable, por ejemplo:

        if tournament.related_id:
            related = await related_repository.find_by_id(tournament.related_id)
            if not related:
                raise EntityNotFoundException("Related", tournament.related_id)
    """
    pass


async def _to_tournament_response(tournament: Tournament, game_repository: GameRepository) -> tuple[Game]:
    game = await game_repository.find_by_id(tournament.game)

    if not game:
        raise EntityNotFoundException("Game", tournament.game)
    # Implementación base sin relaciones (reemplazar con la versión completa)
    return TournamentResponseDTO(
        id=tournament.id,
        name=tournament.name,
        game=GameResponseShortDTO(
            title=game.title,
            genre=game.genre
        ),
        status=tournament.status,
        description=tournament.description,
        organizer=tournament.organizer,
        start_date=tournament.start_date,
        end_date=tournament.end_date,
        prize_pool=tournament.prize_pool,
        created_at=tournament.created_at,
        updated_at=tournament.updated_at,
    )
