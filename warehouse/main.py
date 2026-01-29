from fastapi import FastAPI

from app.api.router import api_router
from app.conf import conf
from app.core.lifespan import lifespan
from app.middlewares import LogMiddleware


def create_app() -> FastAPI:
    app = FastAPI(
        title="loggy-warehouse",
        lifespan=lifespan,
    )
    app.include_router(api_router)
    app.add_middleware(LogMiddleware)
    return app


app = create_app()


def run() -> None:
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=conf.api.host,
        port=conf.api.port,
        log_level=conf.api.log_level,
    )
