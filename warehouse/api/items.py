from pydantic import BaseModel, Field
from fastapi import APIRouter, HTTPException

from app.models.item import Item

router = APIRouter()


class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)


class ItemOut(BaseModel):
    id: int
    name: str


@router.post("/items", response_model=ItemOut, tags=["items"])
async def create_item(payload: ItemCreate) -> ItemOut:
    item = await Item.create(name=payload.name)
    return ItemOut(id=item.id, name=item.name)


@router.get("/items/{item_id}", response_model=ItemOut, tags=["items"])
async def get_item(item_id: int) -> ItemOut:
    item = await Item.get_or_none(id=item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return ItemOut(id=item.id, name=item.name)
