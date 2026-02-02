import contextlib
import typing

import asyncpg
import tortoise

from api.core.conf import conf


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
    await tortoise.Tortoise.init(config=conf.tortoise.model_dump())
    if conf.api.generate_schemas:
        await tortoise.Tortoise.generate_schemas(safe=generate_safe)


async def close_connections() -> None:
    await tortoise.Tortoise.close_connections()
