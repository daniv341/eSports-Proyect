from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.region.application.ports.region_dtos import (
    CreateRegionDTO,
    UpdateRegionDTO,
    RegionResponseDTO,
    RegionListResponseDTO
)
from src.region.application.use_cases.create_region import CreateRegionUseCase
from src.region.application.use_cases.get_region import GetRegionUseCase
from src.region.application.use_cases.update_region import UpdateRegionUseCase
from src.region.application.use_cases.delete_region import DeleteRegionUseCase
from src.region.infrastructure.api.v1.dependencies import (
    get_create_region_use_case,
    get_get_region_use_case,
    get_update_region_use_case,
    get_delete_region_use_case,
)

router = APIRouter(prefix="/regions", tags=["Regions"])

@router.post(
    "/",
    response_model=RegionResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear una nueva region",
)
async def create_region(
    dto: CreateRegionDTO,
    use_case: Annotated[CreateRegionUseCase, Depends(get_create_region_use_case)],
) -> RegionResponseDTO:
    return await use_case.execute(dto)

@router.get(
    "/",
    response_model=RegionListResponseDTO,
    summary="Listar todas las regiones",
)
async def list_regions(
    use_case: Annotated[GetRegionUseCase, Depends(get_get_region_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> RegionListResponseDTO:
    return await use_case.execute_all(skip=skip, limit=limit)

@router.get(
    "/{region_id}",
    response_model=RegionResponseDTO,
    summary="Obtener una region por ID",
)
async def get_region(
    region_id: str,
    use_case: Annotated[GetRegionUseCase, Depends(get_get_region_use_case)],
) -> RegionResponseDTO:
    return await use_case.execute_by_id(region_id)

@router.get(
    "/name/{region_name}",
    response_model=RegionResponseDTO,
    summary="Obtener una region por nombre",
)
async def get_region_by_country(
    region_name: str,
    use_case: Annotated[GetRegionUseCase, Depends(get_get_region_use_case)],
) -> RegionResponseDTO:
    return await use_case.execute_by_country(region_name)

@router.patch(
    "/{region_id}",
    response_model=RegionResponseDTO,
    summary="Actualizar una region por ID",
)
async def update_region_by_id(
    region_id: str,
    dto: UpdateRegionDTO,
    use_case: Annotated[UpdateRegionUseCase, Depends(get_update_region_use_case)],
) -> RegionResponseDTO:
    return await use_case.execute_by_id(region_id, dto)

@router.patch(
    "/name/{region_name}",
    response_model=RegionResponseDTO,
    summary="Actualizar una region por nombre",
)
async def update_region_by_country(
    region_name: str,
    dto: UpdateRegionDTO,
    use_case: Annotated[UpdateRegionUseCase, Depends(get_update_region_use_case)],
) -> RegionResponseDTO:
    return await use_case.execute_by_country(region_name, dto)

@router.delete(
    "/{region_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar una region por ID",
)
async def delete_region_by_id(
    region_id: str,
    use_case: Annotated[DeleteRegionUseCase, Depends(get_delete_region_use_case)],
) -> None:
    await use_case.execute_by_id(region_id)

@router.delete(
    "/name/{region_name}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar una region por nombre",
)
async def delete_region_by_country(
    region_name: str,
    use_case: Annotated[DeleteRegionUseCase, Depends(get_delete_region_use_case)],
) -> None:
    await use_case.execute_by_country(region_name)