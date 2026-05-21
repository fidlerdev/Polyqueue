from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .user import router as user_router
from .group import router as group_router

import core.exception as exc

__all__ = [
    'group_router',
    'user_router',
]


def setup_routers(app: FastAPI):
    app.include_router(user_router)
    app.include_router(group_router)


def register_exception_handler(app: FastAPI) -> None:
    @app.exception_handler(exc.GroupError)
    async def group_error_handler(request: Request, err: exc.GroupError):
        status = 400
        for cls, code in exc.STATUS.items():
            if isinstance(err, cls):
                status = code
                break

        return JSONResponse(
            status_code=status,
            content={
                "error": type(err).__name__,
                "detail": str(err) or type(err).__name__
            }
        )


def init(app: FastAPI) -> None:
    setup_routers(app)
    register_exception_handler(app)
