from src.team.application.ports.team_dtos import TeamResponseDTO, TeamListResponseDTO
from src.team.domain.team_repository import TeamRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.region.domain.region_repository import RegionRepository

from src.region.application.ports.region_dtos import RegionResponseShortDTO

from src.team.application.services.team_validator import _to_team_response, _to_team_validator

class GetTeamUseCase:
    def __init__(self, team_repository: TeamRepository, region_repository: RegionRepository):
        self._repo = team_repository
        self._repo_region = region_repository

    async def execute_by_id(self, team_id: str) -> TeamResponseDTO:
        team = await self._repo.find_by_id(team_id)
        if not team:
            raise EntityNotFoundException("Team", team_id)

        country = await _to_team_validator(team, self._repo_region)

        return TeamResponseDTO(
            id=team.id,
            name=team.name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            tag=team.tag,
            logo_url=team.logo_url,
            status=team.status,
            created_at=team.created_at,
            updated_at=team.updated_at,
        )

    async def execute_all(self, skip: int = 0, limit: int = 20) -> TeamListResponseDTO:
        teams = await self._repo.find_all(skip=skip, limit=limit)

        team_dtos = [
            await _to_team_response(t, self._repo_region)
            for t in teams
        ]

        return TeamListResponseDTO(
            teams=team_dtos,
            total=len(team_dtos),
            skip=skip,
            limit=limit,
        )
