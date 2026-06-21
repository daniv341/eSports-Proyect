from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.platform.application.ports.platform_dtos import (
    CreatePlatformDTO,
    UpdatePlatformDTO,
    PlatformResponseDTO,
    PlatformListResponseDTO,
)
from src.platform.application.use_cases.create_platform import CreatePlatformUseCase
from src.platform.application.use_cases.get_platform import GetPlatformUseCase
from src.platform.application.use_cases.update_platform import UpdatePlatformUseCase
from src.platform.application.use_cases.delete_platform import DeletePlatformUseCase
from src.platform.infrastructure.api.v1.dependencies import (
    get_create_platform_use_case,
    get_get_platform_use_case,
    get_update_platform_use_case,
    get_delete_platform_use_case,
)

router = APIRouter(prefix="/platforms", tags=["Platforms"])


@router.post(
    "/",
    response_model=PlatformResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo platform",
)
async def create_platform(
    dto: CreatePlatformDTO,
    use_case: Annotated[CreatePlatformUseCase, Depends(get_create_platform_use_case)],
) -> PlatformResponseDTO:
    return await use_case.execute(dto)


@router.get(
    "/",
    response_model=PlatformListResponseDTO,
    summary="Listar todos los platforms",
)
async def list_platforms(
    use_case: Annotated[GetPlatformUseCase, Depends(get_get_platform_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> PlatformListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)


@router.get(
    "/{platform_id}",
    response_model=PlatformResponseDTO,
    summary="Obtener un platform por ID",
)
async def get_platform(
    platform_id: str,
    use_case: Annotated[GetPlatformUseCase, Depends(get_get_platform_use_case)],
) -> PlatformResponseDTO:
    return await use_case.execute_by_id(platform_id)


@router.patch(
    "/{platform_id}",
    response_model=PlatformResponseDTO,
    summary="Actualizar datos de un platform",
)
async def update_platform(
    platform_id: str,
    dto: UpdatePlatformDTO,
    use_case: Annotated[UpdatePlatformUseCase, Depends(get_update_platform_use_case)],
) -> PlatformResponseDTO:
    return await use_case.execute(platform_id, dto)


@router.delete(
    "/{platform_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un platform",
)
async def delete_platform(
    platform_id: str,
    use_case: Annotated[DeletePlatformUseCase, Depends(get_delete_platform_use_case)],
) -> None:
    await use_case.execute(platform_id)
