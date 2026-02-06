from contextlib import asynccontextmanager

from fastapi import FastAPI

from warehouse.api.core.logging import logger
from warehouse.api.db import (
    database,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("startup")
    await database.initialize()
    yield
    await database.close_connections()
    logger.info("shutdown")
