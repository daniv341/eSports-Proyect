from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.team.application.ports.team_dtos import (
    CreateTeamDTO,
    UpdateTeamDTO,
    TeamResponseDTO,
    TeamListResponseDTO,
)
from src.team.application.use_cases.create_team import CreateTeamUseCase
from src.team.application.use_cases.get_team import GetTeamUseCase
from src.team.application.use_cases.update_team import UpdateTeamUseCase
from src.team.application.use_cases.delete_team import DeleteTeamUseCase
from src.team.infrastructure.api.v1.dependencies import (
    get_create_team_use_case,
    get_get_team_use_case,
    get_update_team_use_case,
    get_delete_team_use_case,
)

router = APIRouter(prefix="/teams", tags=["Teams"])


@router.post(
    "/",
    response_model=TeamResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo team",
)
async def create_team(
    dto: CreateTeamDTO,
    use_case: Annotated[CreateTeamUseCase, Depends(get_create_team_use_case)],
) -> TeamResponseDTO:
    return await use_case.execute(dto)


@router.get(
    "/",
    response_model=TeamListResponseDTO,
    summary="Listar todos los teams",
)
async def list_teams(
    use_case: Annotated[GetTeamUseCase, Depends(get_get_team_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> TeamListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)


@router.get(
    "/{team_id}",
    response_model=TeamResponseDTO,
    summary="Obtener un team por ID",
)
async def get_team(
    team_id: str,
    use_case: Annotated[GetTeamUseCase, Depends(get_get_team_use_case)],
) -> TeamResponseDTO:
    return await use_case.execute_by_id(team_id)


@router.patch(
    "/{team_id}",
    response_model=TeamResponseDTO,
    summary="Actualizar datos de un team",
)
async def update_team(
    team_id: str,
    dto: UpdateTeamDTO,
    use_case: Annotated[UpdateTeamUseCase, Depends(get_update_team_use_case)],
) -> TeamResponseDTO:
    return await use_case.execute(team_id, dto)


@router.delete(
    "/{team_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un team",
)
async def delete_team(
    team_id: str,
    use_case: Annotated[DeleteTeamUseCase, Depends(get_delete_team_use_case)],
) -> None:
    await use_case.execute(team_id)
