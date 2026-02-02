from fastapi import FastAPI

from api.core.conf import conf
from api.core.lifespan import lifespan
from api.core.middlewares import LogMiddleware
from api.v1.routers import api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="warehouse",
        lifespan=lifespan,
    )
    app.include_router(api_router)
    app.add_middleware(LogMiddleware)
    return app


app = create_app()


def run() -> None:
    import uvicorn

    uvicorn.run(
        "warehouse.api.main:app",
        host=conf.api.host,
        port=conf.api.port,
        log_level=conf.api.log_level,
    )
