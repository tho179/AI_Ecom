from pydantic import BaseModel
from typing import Optional


class AddressBase(BaseModel):
    street: str
    city: str
    state: Optional[str]
    zip_code: Optional[str]
    country: str
    is_primary: Optional[bool] = False


class AddressCreate(AddressBase):
    pass


class AddressOut(AddressBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True
