from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from asm_common.config import Settings


def create_service_app(settings: Settings, title: str, version: str = "0.1.0") -> FastAPI:
    app = FastAPI(
        title=title,
        version=version,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.api_cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    return app

