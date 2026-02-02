from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.core.conf import conf
from api.core.logging import logger
from api.db import (
    database,
    redis,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("startup")
    await database.initialize()
    await redis.connect(conf.redis.uri)
    yield
    await database.close_connections()
    await redis.disconnect()
    logger.info("shutdown")
