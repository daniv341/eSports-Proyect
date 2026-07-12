from src.team.domain.team import Team
from src.team.domain.team_repository import TeamRepository
from src.team.application.ports.team_dtos import TeamResponseDTO
from src.shared.exceptions.domain_exceptions import (
    EntityNotFoundException,
    EntityAlreadyExistsException,
)

from src.region.domain.region_repository import RegionRepository

from src.region.application.ports.region_dtos import RegionResponseShortDTO

from src.region.domain.region import Region

async def _to_team_unicity(team: Team, team_repository: TeamRepository
) -> None:
    # Verificar unicidad de name
    existing_name = await team_repository.find_by_name(team.name)
    if existing_name:
        raise EntityAlreadyExistsException("Team", "name", team.name)


async def _to_team_validator(team: Team, region_repository: RegionRepository) -> Region:

    country = await region_repository.find_by_id(team.country)
    if not country:
            raise EntityNotFoundException("Country", team.country)

    return country

async def _to_update_team_validator(team: Team, region_repository: RegionRepository) -> Region | None:
    country = None

    country = await region_repository.find_by_id(team.country)
    if not country:
        raise EntityNotFoundException("Country", team.country)

    return country


async def _to_team_response(team: Team, region_repository: RegionRepository) -> TeamResponseDTO:

    country = await region_repository.find_by_id(team.country)
    if not country:
            raise EntityNotFoundException("Country", team.country)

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
