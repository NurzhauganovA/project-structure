import tortoise
import tortoise.backends
import tortoise.transactions


async def close_connection() -> None:
    """Closes connection given by `default` key in tortoise config."""
    await tortoise.Tortoise.close_connections()
