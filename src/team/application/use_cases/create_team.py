from ulid import ULID

from src.team.application.ports.team_dtos import CreateTeamDTO, TeamResponseDTO
from src.team.domain.team import Team
from src.team.domain.team_repository import TeamRepository

from src.region.domain.region_repository import RegionRepository

from src.region.application.ports.region_dtos import RegionResponseShortDTO

from src.team.application.services.team_validator import _to_team_validator, _to_team_unicity

class CreateTeamUseCase:
    def __init__(self, team_repository: TeamRepository, region_repository: RegionRepository):
        self._repo = team_repository
        self._repo_region = region_repository

    async def execute(self, dto: CreateTeamDTO) -> TeamResponseDTO:
        country =  await _to_team_validator(dto, self._repo_region)

        await _to_team_unicity(dto, self._repo)

        team = Team(
            id=str(ULID()),
            name=dto.name,
            country=dto.country,
            tag=dto.tag,
            logo_url=dto.logo_url
        )

        saved = await self._repo.save(team)

        return TeamResponseDTO(
            id=saved.id,
            name=saved.name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type,
            ),
            tag=saved.tag,
            logo_url=saved.logo_url,
            status=saved.status,
            created_at=saved.created_at,
            updated_at=saved.updated_at,
        )
