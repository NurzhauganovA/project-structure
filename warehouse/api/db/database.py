import contextlib
import typing

import asyncpg
import tortoise

from warehouse.api.core.conf import conf


def _build_tortoise_config() -> dict:
    config = conf.tortoise.model_dump()
    credentials = {
        "host": conf.postgres.host,
        "port": conf.postgres.port,
        "user": conf.postgres.user,
        "password": conf.postgres.password,
        "database": conf.postgres.database,
    }
    if conf.postgres.pool_min_size is not None:
        credentials["minsize"] = conf.postgres.pool_min_size
    if conf.postgres.pool_max_size is not None:
        credentials["maxsize"] = conf.postgres.pool_max_size
    config["connections"] = {
        "default": {
            "engine": "tortoise.backends.asyncpg",
            "credentials": credentials,
        }
    }
    return config


@contextlib.asynccontextmanager
async def database_connection(
    dsn: typing.Optional[str] = None,
) -> typing.AsyncContextManager:
    host = None
    port = None
    user = None
    password = None
    database = None

    if dsn is None:
        host = conf.postgres.host
        port = conf.postgres.port
        user = conf.postgres.user
        password = conf.postgres.password
        database = conf.postgres.database

    connection = await asyncpg.connect(
        dsn=dsn,
        host=host,
        port=port,
        user=user,
        password=password,
        database=database,
    )

    try:
        yield connection
    finally:
        await connection.close()


async def initialize(generate_safe: bool = True) -> None:
    await tortoise.Tortoise.init(config=_build_tortoise_config())
    if conf.api.generate_schemas:
        await tortoise.Tortoise.generate_schemas(safe=generate_safe)


async def close_connections() -> None:
    await tortoise.Tortoise.close_connections()
