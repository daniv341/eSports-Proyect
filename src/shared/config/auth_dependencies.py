from typing import Annotated

from fastapi import Depends, HTTPException, Security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.shared.config.security import decode_token
from src.user.infrastructure.api.v1.dependencies import UserRepoDep
from src.user.domain.user import User

bearer_scheme = HTTPBearer()


async def get_current_user(
    repo: UserRepoDep,
    credentials: HTTPAuthorizationCredentials = Security(bearer_scheme),
    
) -> User:

    token = credentials.credentials

    payload = decode_token(token)

    user_id = payload.get("sub")

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )

    user = await repo.find_by_id(user_id)

    if not user:
        raise HTTPException(
            status_code=401,
            detail="Usuario no encontrado"
        )

    return user


CurrentUser = Annotated[User, Depends(get_current_user)]