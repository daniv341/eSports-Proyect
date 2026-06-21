from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.player.application.ports.player_dtos import (
    CreatePlayerDTO,
    UpdatePlayerDTO,
    PlayerResponseDTO,
    PlayerListResponseDTO,
)
from src.player.application.use_cases.create_player import CreatePlayerUseCase
from src.player.application.use_cases.get_player import GetPlayerUseCase
from src.player.application.use_cases.update_player import UpdatePlayerUseCase
from src.player.application.use_cases.delete_player import DeletePlayerUseCase
from src.player.infrastructure.api.v1.dependencies import (
    get_create_player_use_case,
    get_get_player_use_case,
    get_update_player_use_case,
    get_delete_player_use_case,
)

router = APIRouter(prefix="/players", tags=["Players"])


@router.post(
    "/",
    response_model=PlayerResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo player",
)
async def create_player(
    dto: CreatePlayerDTO,
    use_case: Annotated[CreatePlayerUseCase, Depends(get_create_player_use_case)],
) -> PlayerResponseDTO:
    return await use_case.execute(dto)


@router.get(
    "/",
    response_model=PlayerListResponseDTO,
    summary="Listar todos los players",
)
async def list_players(
    use_case: Annotated[GetPlayerUseCase, Depends(get_get_player_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> PlayerListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)


@router.get(
    "/{player_id}",
    response_model=PlayerResponseDTO,
    summary="Obtener un player por ID",
)
async def get_player(
    player_id: str,
    use_case: Annotated[GetPlayerUseCase, Depends(get_get_player_use_case)],
) -> PlayerResponseDTO:
    return await use_case.execute_by_id(player_id)


@router.patch(
    "/{player_id}",
    response_model=PlayerResponseDTO,
    summary="Actualizar datos de un player",
)
async def update_player(
    player_id: str,
    dto: UpdatePlayerDTO,
    use_case: Annotated[UpdatePlayerUseCase, Depends(get_update_player_use_case)],
) -> PlayerResponseDTO:
    return await use_case.execute(player_id, dto)


@router.delete(
    "/{player_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un player",
)
async def delete_player(
    player_id: str,
    use_case: Annotated[DeletePlayerUseCase, Depends(get_delete_player_use_case)],
) -> None:
    await use_case.execute(player_id)
