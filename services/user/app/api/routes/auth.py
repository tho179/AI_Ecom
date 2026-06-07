from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.schemas.user import UserCreate, Token, TokenRefresh
from app.services.user_service import UserService
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=Token)
async def register(data: UserCreate, db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    user = await svc.register(data)
    auth = AuthService()
    access, refresh = await auth.create_tokens(subject=str(user.id), role=user.role)
    return {"access_token": access, "token_type": "bearer", "refresh_token": refresh}


@router.post("/login", response_model=Token)
async def login(form: UserCreate, db: AsyncSession = Depends(get_db)):
    svc = UserService(db)
    user = await svc.authenticate(form.email, form.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_credentials")
    auth = AuthService()
    access, refresh = await auth.create_tokens(subject=str(user.id), role=user.role)
    return {"access_token": access, "token_type": "bearer", "refresh_token": refresh}


@router.post("/refresh", response_model=Token)
async def refresh(token: TokenRefresh):
    auth = AuthService()
    try:
        access, refresh = await auth.refresh(token.refresh_token)
    except Exception:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid_refresh")
    return {"access_token": access, "token_type": "bearer", "refresh_token": refresh}


@router.post("/revoke")
async def revoke(token: TokenRefresh):
    auth = AuthService()
    await auth.revoke_refresh(token.refresh_token)
    return {"revoked": True}
