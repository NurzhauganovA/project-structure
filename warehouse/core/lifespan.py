from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import database, redis_module
from app.conf import conf
from app.logging_module import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("startup")
    await database.initialize()
    await redis_module.connect(conf.redis.uri)
    yield
    await database.close_connections()
    await redis_module.disconnect()
    logger.info("shutdown")
