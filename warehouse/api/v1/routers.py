import fastapi

from .endpoints import item


api_router = fastapi.APIRouter(prefix="/v1")
api_router.include_router(item.router, tags=["item"])
