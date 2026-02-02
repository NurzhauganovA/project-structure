from pydantic import (
    BaseModel,
    Field,
    ConfigDict,
)
from datetime import datetime


class ItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255, description="Название товара")


class ItemCreate(ItemBase):
    pass


class ItemUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=255)


class ItemResponse(ItemBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
