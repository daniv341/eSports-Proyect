from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.game.application.ports.game_dtos import (
    CreateGameDTO,
    UpdateGameDTO,
    GameResponseDTO,
    GameListResponseDTO
)
from src.game.application.use_cases.create_game import CreateGameUseCase
from src.game.application.use_cases.get_game import GetGameUseCase
from src.game.application.use_cases.update_game import UpdateGameUseCase
from src.game.application.use_cases.delete_game import DeleteGameUseCase
from src.game.infrastructure.api.v1.dependencies import (
    get_create_game_use_case,
    get_get_game_use_case,
    get_update_game_use_case,
    get_delete_game_use_case,
)

# prefijo /games para todas las rutas de este router, y tag "Games" para agruparlas en la documentación de la API
router = APIRouter(prefix="/games", tags=["Games"])

# post para crear un juego
@router.post(
    "/",
    response_model=GameResponseDTO,
    status_code=status.HTTP_201_CREATED,
    summary="Crear un nuevo juego",
)
async def create_game(
    dto: CreateGameDTO, # se recibe el dto para crear un juego
    use_case: Annotated[CreateGameUseCase, Depends(get_create_game_use_case)],
) -> GameResponseDTO: # se inyecta el caso de uso para crear un juego y devuelve un GameResponseDTO
    return await use_case.execute(dto)

# get para devolver todos los juegos con paginacion(skip y limit)
@router.get(
    "/",
    response_model=GameListResponseDTO,
    summary="Listar todos los juegos",
)
async def list_games(
    use_case: Annotated[GetGameUseCase, Depends(get_get_game_use_case)],
    skip: int = 0,
    limit: int = 20,
) -> GameListResponseDTO: # se inyecta el caso de uso para obtener todos los juegos y devuelve un GameListResponseDTO
    return await use_case.execute_all(skip=skip, limit=limit)

# get para devolver un juego por su id
@router.get(
    "/{game_id}",
    response_model=GameResponseDTO,
    summary="Obtener un juego por ID",
)
async def get_game_by_id(
    game_id: str, # se recibe el id del juego
    use_case: Annotated[GetGameUseCase, Depends(get_get_game_use_case)],
) -> GameResponseDTO: # se inyecta el caso de uso para obtener un juego y devuelve un GameResponseDTO
    return await use_case.execute_by_id(game_id)

# asegurate de que no tengan la misma ruta, por eso puse /title porque de no tenerlo tiene la misma ruta que get_game_by_id por mas de que el argumento sea {game_title}
@router.get(
    "/title/{game_title}",
    response_model=GameResponseDTO,
    summary="Obtener un juego por título",
)
async def get_game_by_title(
    game_title: str,
    use_case: Annotated[GetGameUseCase, Depends(get_get_game_use_case)],
) -> GameResponseDTO:
    return await use_case.execute_by_title(game_title)

# patch para actualizar un juego por su id
@router.patch(
    "/{game_id}",
    response_model=GameResponseDTO,
    summary="Actualizar un juego por ID",
)
async def update_game_by_id(
    game_id: str, # se recibe el id del juego a actualizar
    dto: UpdateGameDTO, # se recibe el dto para actualizar un juego
    use_case: Annotated[UpdateGameUseCase, Depends(get_update_game_use_case)],
) -> GameResponseDTO: # se inyecta el caso de uso para actualizar un juego y devuelve un GameResponseDTO
    return await use_case.execute_by_id(game_id, dto)

@router.patch(
    "/title/{game_title}",
    response_model=GameResponseDTO,
    summary="Actualizar un juego por title",
)
async def update_game_by_id(
    game_title: str,
    dto: UpdateGameDTO,
    use_case: Annotated[UpdateGameUseCase, Depends(get_update_game_use_case)],
) -> GameResponseDTO: # se inyecta el caso de uso para actualizar un juego y devuelve un GameResponseDTO
    return await use_case.execute_by_title(game_title, dto)

# delete para eliminar un juego por su id
@router.delete(
    "/{game_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un juego por ID",
)
async def delete_game_by_id(
    game_id: str, # se recibe el id del juego a eliminar
    use_case: Annotated[DeleteGameUseCase, Depends(get_delete_game_use_case)],
) -> None: # se inyecta el caso de uso para eliminar un juego y no devuelve nada
    await use_case.execute_by_id(game_id)

# delete para eliminar un juego por su titulo
@router.delete(
    "/title/{game_title}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un juego por title",
)
async def delete_game_by_title(
    game_title: str, 
    use_case: Annotated[DeleteGameUseCase, Depends(get_delete_game_use_case)],
) -> None:
    await use_case.execute_by_title(game_title)