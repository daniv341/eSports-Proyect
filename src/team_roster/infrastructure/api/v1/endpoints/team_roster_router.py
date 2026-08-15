from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.team_roster.application.ports.team_roster_dtos import (
    CreateTeamRosterDTO,
    TeamRosterResponseDTO,
    PlayerToRosterDTO,
    SetCaptainDTO,
    TeamRosterListResponseDTO,
)
from src.team_roster.application.use_cases.create_team_roster import CreateTeamRosterUseCase
from src.team_roster.application.use_cases.get_team_roster import GetTeamRosterUseCase
from src.team_roster.application.use_cases.add_player import AddPlayerToRosterUseCase
from src.team_roster.application.use_cases.remove_player import RemovePlayerFromRosterUseCase
from src.team_roster.application.use_cases.set_captain import SetCaptainToRosterUseCase
from src.team_roster.application.use_cases.delete_team_roster import DeleteTeamRosterUseCase
from src.team_roster.infrastructure.api.v1.dependencies import (
    get_create_team_roster_use_case,
    get_get_team_roster_use_case,
    get_add_player_use_case,
    get_remove_player_use_case,
    get_set_captain_use_case,
    get_delete_team_roster_use_case,
)

router = APIRouter(prefix="/team_rosters", tags=["TeamRosters"])


@router.post(
    "/",
    response_model=TeamRosterResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo team_roster",
)
async def create_team_roster(
    dto: CreateTeamRosterDTO,
    use_case: Annotated[CreateTeamRosterUseCase, Depends(get_create_team_roster_use_case)],
) -> TeamRosterResponseDTO:
    return await use_case.execute(dto)


@router.get(
    "/",
    response_model=TeamRosterListResponseDTO,
    summary="Listar todos los team_rosters",
)
async def list_team_rosters(
    use_case: Annotated[GetTeamRosterUseCase, Depends(get_get_team_roster_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> TeamRosterListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)


@router.get(
    "/{team_roster_id}",
    response_model=TeamRosterResponseDTO,
    summary="Obtener un team_roster por ID",
)
async def get_team_roster(
    team_roster_id: str,
    use_case: Annotated[GetTeamRosterUseCase, Depends(get_get_team_roster_use_case)],
) -> TeamRosterResponseDTO:
    return await use_case.execute_by_id(team_roster_id)


@router.post(
    "/{team_roster_id}/addplayer",
    status_code=status.HTTP_201_CREATED,
    response_model=TeamRosterResponseDTO,
    summary="Agregar player a un team_roster",
)
async def add_player_to_roster(
    team_roster_id: str,
    dto: PlayerToRosterDTO,
    use_case: Annotated[AddPlayerToRosterUseCase, Depends(get_add_player_use_case)],
) -> TeamRosterResponseDTO:
    return await use_case.execute(team_roster_id, dto)

@router.delete(
    "/{team_roster_id}/deleteplayer",
    summary="Eliminar un player de un team_roster",
)
async def delete_player_from_roster(
    team_roster_id: str,
    dto: PlayerToRosterDTO,
    use_case: Annotated[RemovePlayerFromRosterUseCase, Depends(get_remove_player_use_case)],
) -> TeamRosterResponseDTO:
    return await use_case.execute(team_roster_id, dto)

@router.post(
    "/{team_roster_id}/setcaptain",
    response_model=TeamRosterResponseDTO,
    summary="Agregar/Actualizar captain de un team_roster",
)
async def set_captain_from_roster(
    team_roster_id: str,
    dto: SetCaptainDTO,
    use_case: Annotated[SetCaptainToRosterUseCase, Depends(get_set_captain_use_case)],
) -> TeamRosterResponseDTO:
    return await use_case.execute(team_roster_id, dto)

@router.delete(
    "/{team_roster_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un team_roster",
)
async def delete_team_roster(
    team_roster_id: str,
    use_case: Annotated[DeleteTeamRosterUseCase, Depends(get_delete_team_roster_use_case)],
) -> None:
    await use_case.execute(team_roster_id)
