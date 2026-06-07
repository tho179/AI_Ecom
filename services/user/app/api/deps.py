from fastapi import Depends, HTTPException, status, Header
from app.db.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.security import decode_token
from app.repositories.user_repo import UserRepository
from typing import Optional


async def get_db_session(db: AsyncSession = Depends(get_db)) -> AsyncSession:
    return db


async def get_current_user(authorization: Optional[str] = Header(None), db: AsyncSession = Depends(get_db_session)):
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="missing_token")
    try:
        scheme, token = authorization.split()
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_header")
    if scheme.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_scheme")
    try:
        data = decode_token(token)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_token")

    user_repo = UserRepository(db)
    user = await user_repo.get(int(data.get("sub")))
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="user_not_found")
    return user


def require_role(required_role: str):
    async def _require_role(user = Depends(get_current_user)):
        # simple role check; roles can be hierarchical if desired
        if getattr(user, "role", "") != required_role and not getattr(user, "is_superuser", False):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")
        return user

    return _require_role
