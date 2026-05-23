from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field

from src.schemas.user import UserPublic


class ItemCreate(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    description: str | None = None
    price: Decimal = Field(..., gt=0, decimal_places=2)


class ItemUpdate(BaseModel):
    title: str | None = Field(None, min_length=2, max_length=200)
    description: str | None = None
    price: Decimal | None = Field(None, gt=0, decimal_places=2)


class ItemResponse(BaseModel):
    id: int
    title: str
    description: str | None
    price: Decimal
    owner_id: int
    owner: UserPublic
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class ItemList(BaseModel):
    total: int
    items: list[ItemResponse]
