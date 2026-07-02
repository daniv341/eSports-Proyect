from src.tournament.domain.tournament_repository import TournamentRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException


class DeleteTournamentUseCase:
    def __init__(self, tournament_repository: TournamentRepository):
        self._repo = tournament_repository

    async def execute(self, tournament_id: str) -> None:
        tournament = await self._repo.find_by_id(tournament_id)
        if not tournament:
            raise EntityNotFoundException("Tournament", tournament_id)

        await self._repo.delete(tournament_id)
