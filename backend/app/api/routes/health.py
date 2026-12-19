"""Health check API routes."""

from fastapi import APIRouter, Depends, status

from app.config import Settings, get_settings
from app.schemas.common import HealthResponse

router = APIRouter(tags=["Health"])


@router.get(
    "/health",
    response_model=HealthResponse,
    status_code=status.HTTP_200_OK,
    summary="Check service health",
    description="Returns service health status, application name, and API version.",
)
def health_check(settings: Settings = Depends(get_settings)) -> HealthResponse:
    """Return current API health metadata."""
    return HealthResponse(
        status="ok",
        application_name=settings.app_name,
        api_version=settings.api_version,
    )
