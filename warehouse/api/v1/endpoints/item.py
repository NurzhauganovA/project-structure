import fastapi

from warehouse.api import (
    controllers,
    schemas,
)

router = fastapi.APIRouter()


@router.get(
    "/item/{item_id}",
    summary="Get item",
    response_model=schemas.ItemResponse,
)
async def item_get(item_id: int):
    """Get item with provided ID."""

    return await controllers.item_get(item_id)


@router.post(
    "/item",
    summary="Create item",
    response_model=schemas.ItemResponse,
    status_code=201,
)
async def item_create(payload: schemas.ItemCreate):
    """Create item."""

    return await controllers.item_create(payload)
