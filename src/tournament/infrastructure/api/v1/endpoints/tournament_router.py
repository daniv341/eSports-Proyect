from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.tournament.application.ports.tournament_dtos import (
    CreateTournamentDTO,
    UpdateTournamentDTO,
    TournamentResponseDTO,
    TournamentListResponseDTO,
)
from src.tournament.application.use_cases.create_tournament import CreateTournamentUseCase
from src.tournament.application.use_cases.get_tournament import GetTournamentUseCase
from src.tournament.application.use_cases.update_tournament import UpdateTournamentUseCase
from src.tournament.application.use_cases.delete_tournament import DeleteTournamentUseCase
from src.tournament.infrastructure.api.v1.dependencies import (
    get_create_tournament_use_case,
    get_get_tournament_use_case,
    get_update_tournament_use_case,
    get_delete_tournament_use_case,
)

router = APIRouter(prefix="/tournaments", tags=["Tournaments"])


@router.post(
    "/",
    response_model=TournamentResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo tournament",
)
async def create_tournament(
    dto: CreateTournamentDTO,
    use_case: Annotated[CreateTournamentUseCase, Depends(get_create_tournament_use_case)],
) -> TournamentResponseDTO:
    return await use_case.execute(dto)


@router.get(
    "/",
    response_model=TournamentListResponseDTO,
    summary="Listar todos los tournaments",
)
async def list_tournaments(
    use_case: Annotated[GetTournamentUseCase, Depends(get_get_tournament_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> TournamentListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)


@router.get(
    "/{tournament_id}",
    response_model=TournamentResponseDTO,
    summary="Obtener un tournament por ID",
)
async def get_tournament(
    tournament_id: str,
    use_case: Annotated[GetTournamentUseCase, Depends(get_get_tournament_use_case)],
) -> TournamentResponseDTO:
    return await use_case.execute_by_id(tournament_id)


@router.patch(
    "/{tournament_id}",
    response_model=TournamentResponseDTO,
    summary="Actualizar datos de un tournament",
)
async def update_tournament(
    tournament_id: str,
    dto: UpdateTournamentDTO,
    use_case: Annotated[UpdateTournamentUseCase, Depends(get_update_tournament_use_case)],
) -> TournamentResponseDTO:
    return await use_case.execute(tournament_id, dto)


@router.delete(
    "/{tournament_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un tournament",
)
async def delete_tournament(
    tournament_id: str,
    use_case: Annotated[DeleteTournamentUseCase, Depends(get_delete_tournament_use_case)],
) -> None:
    await use_case.execute(tournament_id)
