"""FastAPI application entrypoint for OpsPilot AI."""

from fastapi import Depends, FastAPI, status
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import api_router
from app.config import Settings, get_settings
from app.schemas.common import RootResponse


def create_app() -> FastAPI:
    """Create and configure the OpsPilot AI FastAPI application."""
    settings = get_settings()

    application = FastAPI(
        title=settings.app_name,
        version=settings.api_version,
        debug=settings.debug,
        description="OpsPilot AI — Agentic AI-powered business operations and invoice intelligence platform.",
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(api_router, prefix=settings.api_v1_prefix)

    @application.get(
        "/",
        response_model=RootResponse,
        status_code=status.HTTP_200_OK,
        tags=["Root"],
        summary="Service root",
        description="Returns the project name and operational status.",
    )
    def read_root(current_settings: Settings = Depends(get_settings)) -> RootResponse:
        """Return basic service identification and status."""
        return RootResponse(
            name=current_settings.app_name,
            status="ok",
        )

    return application


app = create_app()
