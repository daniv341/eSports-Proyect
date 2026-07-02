from ulid import ULID

from src.tournament.application.ports.tournament_dtos import CreateTournamentDTO, TournamentResponseDTO
from src.tournament.domain.tournament import Tournament
from src.tournament.domain.tournament_repository import TournamentRepository

from src.game.domain.game_repository import GameRepository

from src.game.application.ports.game_dtos import GameResponseShortDTO

from src.tournament.application.services.tournament_validator import _to_tournament_validator, _to_tournament_unicity

class CreateTournamentUseCase:
    def __init__(self, tournament_repository: TournamentRepository, game_repository: GameRepository):
        self._repo = tournament_repository
        self._repo_game = game_repository

    async def execute(self, dto: CreateTournamentDTO) -> TournamentResponseDTO:
        game = await _to_tournament_validator(dto, self._repo_game)

        await _to_tournament_unicity(dto, self._repo)
        
        tournament = Tournament(
            id=str(ULID()),
            name=dto.name,
            game=dto.game,
            description=dto.description,
            organizer=dto.organizer,
            start_date=dto.start_date,
            end_date=dto.end_date,
            prize_pool=dto.prize_pool,
        )

        saved = await self._repo.save(tournament)

        return TournamentResponseDTO(
            id=saved.id,
            name=saved.name,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            status=saved.status,
            description=saved.description,
            organizer=saved.organizer,
            start_date=saved.start_date,
            end_date=saved.end_date,
            prize_pool=saved.prize_pool,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
