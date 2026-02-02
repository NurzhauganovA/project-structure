from fastapi import HTTPException

from warehouse.api import (
    models,
    schemas,
)


async def item_get(item_id: int) -> models.Item:
    item = await models.Item.get_or_none(id=item_id)
    if item is None:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


async def item_create(payload: schemas.ItemCreate) -> models.Item:
    try:
        return await models.Item.create(name=payload.name)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
