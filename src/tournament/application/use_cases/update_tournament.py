from src.tournament.application.ports.tournament_dtos import UpdateTournamentDTO, TournamentResponseDTO
from src.tournament.domain.tournament_repository import TournamentRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.game.domain.game_repository import GameRepository
from src.game.application.ports.game_dtos import GameResponseShortDTO

from src.tournament.application.services.tournament_validator import _to_tournament_validator

class UpdateTournamentUseCase:
    def __init__(self, tournament_repository: TournamentRepository, game_repository: GameRepository):
        self._repo = tournament_repository
        self._repo_game = game_repository

    async def execute(self, tournament_id: str, dto: UpdateTournamentDTO) -> TournamentResponseDTO:
        tournament = await self._repo.find_by_id(tournament_id)
        if not tournament:
            raise EntityNotFoundException("Tournament", tournament_id)
        
        game = await _to_tournament_validator(tournament, self._repo_game)

        if dto.status is not None:
            tournament.change_status_tournament(dto.status)
            tournament.description = dto.description
        if dto.description is not None:
            tournament.description = dto.description
        if dto.start_date is not None:
            tournament.start_date = dto.start_date
        if dto.end_date is not None:
            tournament.end_date = dto.end_date
        if dto.prize_pool is not None:
            tournament.prize_pool = dto.prize_pool

        tournament._touch()
        updated = await self._repo.update(tournament)

        return TournamentResponseDTO(
            id=updated.id,
            name=updated.name,
            game=GameResponseShortDTO(
                title=game.title,
                genre=game.genre
            ),
            status=updated.status,
            description=updated.description,
            organizer=updated.organizer,
            start_date=updated.start_date,
            end_date=updated.end_date,
            prize_pool=updated.prize_pool,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
