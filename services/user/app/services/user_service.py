from app.repositories.user_repo import UserRepository
from app.core.security import get_password_hash, verify_password
from app.models.user import User
from app.models.address import Address
from app.schemas.user import UserCreate, UserUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from typing import Optional


class UserService:
    def __init__(self, db: AsyncSession):
        self.repo = UserRepository(db)

    async def register(self, data: UserCreate) -> User:
        existing = await self.repo.get_by_email(data.email)
        if existing:
            raise ValueError("email_taken")
        hashed = get_password_hash(data.password)
        user = User(email=data.email, full_name=data.full_name, hashed_password=hashed)
        return await self.repo.create(user)

    async def authenticate(self, email: str, password: str) -> Optional[User]:
        user = await self.repo.get_by_email(email)
        if not user:
            return None
        if not verify_password(password, user.hashed_password):
            return None
        return user

    async def get_profile(self, user_id: int) -> Optional[User]:
        return await self.repo.get(user_id)

    async def update_profile(self, user_id: int, data: UserUpdate) -> User:
        user = await self.repo.get(user_id)
        if not user:
            raise ValueError("not_found")
        update_data = {}
        if data.full_name is not None:
            update_data["full_name"] = data.full_name
        if data.password is not None:
            update_data["hashed_password"] = get_password_hash(data.password)
        return await self.repo.update(user, **update_data)

    # Address management
    async def add_address(self, user_id: int, addr: dict) -> Address:
        address = Address(user_id=user_id, **addr)
        if addr.get("is_primary"):
            # ensure only one primary per user
            addresses = await self.repo.list_addresses(user_id)
            for a in addresses:
                if a.is_primary:
                    a.is_primary = False
        return await self.repo.add_address(address)

    async def list_addresses(self, user_id: int):
        return await self.repo.list_addresses(user_id)

    async def delete_address(self, user_id: int, address_id: int):
        addr = await self.repo.get_address(address_id)
        if not addr or addr.user_id != user_id:
            raise ValueError("not_found")
        await self.repo.delete_address(addr)
