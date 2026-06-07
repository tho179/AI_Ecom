from fastapi import APIRouter, Depends, HTTPException, status, Header
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.user_service import UserService
from app.schemas.user import UserOut, UserUpdate
from app.schemas.address import AddressCreate, AddressOut
from app.core.security import decode_token
from typing import Optional

router = APIRouter(prefix="/users", tags=["users"])


async def get_current_user_id(authorization: Optional[str] = Header(None)) -> int:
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
    return int(data.get("sub"))


@router.get("/me", response_model=UserOut)
async def read_me(user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    user = await svc.get_profile(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="not_found")
    return user


@router.put("/me", response_model=UserOut)
async def update_me(payload: UserUpdate, user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    user = await svc.update_profile(user_id, payload)
    return user


@router.post("/me/addresses", response_model=AddressOut)
async def add_address(payload: AddressCreate, user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    addr = await svc.add_address(user_id, payload.dict())
    return addr


@router.get("/me/addresses", response_model=list[AddressOut])
async def list_addresses(user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    return await svc.list_addresses(user_id)


@router.delete("/me/addresses/{address_id}")
async def delete_address(address_id: int, user_id: int = Depends(get_current_user_id), db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    await svc.delete_address(user_id, address_id)
    return {"deleted": True}
