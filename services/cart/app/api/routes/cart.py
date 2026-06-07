from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.services.cart_service import CartService
from app.schemas.cart import AddToCartRequest, RemoveFromCartRequest, UpdateCartItemRequest
from typing import Any

router = APIRouter(prefix="/cart", tags=["cart"])


@router.post("/add")
async def add_to_cart(payload: AddToCartRequest, db: AsyncSession = Depends(get_db)) -> Any:
    svc = CartService(db)
    try:
        item = await svc.add_to_cart(payload)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    return {"added": True, "item_id": str(item.cart_item_id)}


@router.post("/remove")
async def remove_from_cart(payload: RemoveFromCartRequest, db: AsyncSession = Depends(get_db)) -> Any:
    svc = CartService(db)
    try:
        await svc.remove_from_cart(payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="item_not_found")
    return {"removed": True}


@router.post("/update")
async def update_quantity(payload: UpdateCartItemRequest, db: AsyncSession = Depends(get_db)) -> Any:
    svc = CartService(db)
    try:
        updated = await svc.update_quantity(payload)
    except ValueError:
        raise HTTPException(status_code=404, detail="item_not_found")
    return {"updated": True, "cart_item_id": str(updated.cart_item_id), "quantity": updated.quantity}


@router.get("/user/{user_id}")
async def get_cart(user_id: str, db: AsyncSession = Depends(get_db)) -> Any:
    svc = CartService(db)
    cart = await svc.get_cart(user_id)
    return cart


@router.post("/{cart_id}/checkout")
async def checkout(cart_id: str, db: AsyncSession = Depends(get_db)) -> Any:
    # cart_id provided but service uses user_id; for demo assume user_id param in query or cached
    raise HTTPException(status_code=501, detail="Use POST /cart/user/{user_id}/checkout")


@router.post("/user/{user_id}/checkout")
async def checkout_user_cart(user_id: str, db: AsyncSession = Depends(get_db)) -> Any:
    svc = CartService(db)
    payload = await svc.checkout(user_id)
    return {"checked_out": True, "cart": payload}
