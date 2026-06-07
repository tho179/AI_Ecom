from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update, delete
from app.models.user import User
from app.models.address import Address
from typing import Optional


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_email(self, email: str) -> Optional[User]:
        q = await self.db.execute(select(User).filter(User.email == email))
        return q.scalars().first()

    async def get(self, user_id: int) -> Optional[User]:
        q = await self.db.execute(select(User).filter(User.id == user_id))
        return q.scalars().first()

    async def create(self, user: User) -> User:
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def update(self, user: User, **kwargs) -> User:
        for k, v in kwargs.items():
            setattr(user, k, v)
        self.db.add(user)
        await self.db.flush()
        await self.db.refresh(user)
        return user

    async def delete(self, user: User) -> None:
        await self.db.delete(user)
        await self.db.flush()

    # Address helpers
    async def add_address(self, address: Address) -> Address:
        self.db.add(address)
        await self.db.flush()
        await self.db.refresh(address)
        return address

    async def list_addresses(self, user_id: int):
        q = await self.db.execute(select(Address).filter(Address.user_id == user_id))
        return q.scalars().all()

    async def get_address(self, address_id: int) -> Optional[Address]:
        q = await self.db.execute(select(Address).filter(Address.id == address_id))
        return q.scalars().first()

    async def delete_address(self, address: Address) -> None:
        await self.db.delete(address)
        await self.db.flush()
