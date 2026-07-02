from src.tournament.application.ports.tournament_dtos import TournamentResponseDTO, TournamentListResponseDTO
from src.tournament.domain.tournament_repository import TournamentRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.game.domain.game_repository import GameRepository
from src.game.application.ports.game_dtos import GameResponseShortDTO

from src.tournament.application.services.tournament_validator import _to_tournament_validator, _to_tournament_response

class GetTournamentUseCase:
    def __init__(self, tournament_repository: TournamentRepository, game_repository: GameRepository):
        self._repo = tournament_repository
        self._repo_game = game_repository

    async def execute_by_id(self, tournament_id: str) -> TournamentResponseDTO:
        tournament = await self._repo.find_by_id(tournament_id)
        if not tournament:
            raise EntityNotFoundException("Tournament", tournament_id)
        
        game = await _to_tournament_validator(tournament, self._repo_game)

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

    async def execute_all(self, skip: int = 0, limit: int = 20) -> TournamentListResponseDTO:
        tournaments = await self._repo.find_all(skip=skip, limit=limit)

        tournament_dtos = [
            await _to_tournament_response(t, self._repo_game)
            for t in tournaments
        ]

        return TournamentListResponseDTO(
            tournaments=tournament_dtos,
            total=len(tournament_dtos),
            skip=skip,
            limit=limit,
        )
