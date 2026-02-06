from fastapi import FastAPI

from warehouse.api.core.conf import conf
from warehouse.api.core.lifespan import lifespan
from warehouse.api.core.middlewares import LogMiddleware
from warehouse.api.v1.routers import api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="warehouse",
        lifespan=lifespan,
        openapi_url='/api/v1/openapi.json' if conf.api.debug else '',
        swagger_ui_parameters={
            'docExpansion': None,
            'jsonEditor': True,
            'operationsSorter': 'alpha',
            'tagsSorter': 'alpha',
            'defaultModelsExpandDepth': -1,
            'deepLinking': True,
            'persistAuthorization': True,
            'displayOperationId': False,
            'displayRequestDuration': True,
            'tryItOutEnabled': True,
        },
    )
    app.include_router(api_router)
    app.add_middleware(LogMiddleware)
    return app


app = create_app()
