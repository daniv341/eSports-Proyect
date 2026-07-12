from src.team.application.ports.team_dtos import UpdateTeamDTO, TeamResponseDTO
from src.team.domain.team_repository import TeamRepository
from src.shared.exceptions.domain_exceptions import EntityNotFoundException

from src.region.domain.region_repository import RegionRepository

from src.region.application.ports.region_dtos import RegionResponseShortDTO

from src.team.application.services.team_validator import _to_update_team_validator

class UpdateTeamUseCase:
    def __init__(self, team_repository: TeamRepository, region_repository: RegionRepository):
        self._repo = team_repository
        self._repo_region = region_repository

    async def execute(self, team_id: str, dto: UpdateTeamDTO) -> TeamResponseDTO:
        team = await self._repo.find_by_id(team_id)
        if not team:
            raise EntityNotFoundException("Team", team_id)

        country =  await _to_update_team_validator(team, self._repo_region)

        if dto.name is not None:
            team.name = dto.name
        if dto.country is not None:
            team.country = dto.country
        if dto.tag is not None:
            team.tag = dto.tag
        if dto.logo_url is not None:
            team.logo_url = dto.logo_url
        if dto.status is not None:
            team.banned_changed_to_suspended(dto.status)
            team.status = dto.status

        team._touch()
        updated = await self._repo.update(team)

        country = await self._repo_region.find_by_id(updated.country)

        return TeamResponseDTO(
            id=updated.id,
            name=updated.name,
            country=RegionResponseShortDTO(
                country=country.country,
                type=country.type
            ),
            tag=updated.tag,
            logo_url=updated.logo_url,
            status=updated.status,
            created_at=updated.created_at,
            updated_at=updated.updated_at,
        )
