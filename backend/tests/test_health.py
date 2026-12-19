"""Automated tests for health and core endpoints."""

from pathlib import Path
import sys

from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.config import get_settings
from app.main import app

client = TestClient(app)


def test_root_endpoint() -> None:
    """Root endpoint should return application name and status."""
    settings = get_settings()
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "name": settings.app_name,
        "status": "ok",
    }


def test_health_endpoint() -> None:
    """Health endpoint should return status, application name, and API version."""
    settings = get_settings()
    response = client.get(f"{settings.api_v1_prefix}/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "application_name": settings.app_name,
        "api_version": settings.api_version,
    }


def test_list_invoices_returns_empty_list() -> None:
    """Invoices list endpoint should return an empty list before DB integration."""
    settings = get_settings()
    response = client.get(f"{settings.api_v1_prefix}/invoices")

    assert response.status_code == 200
    assert response.json() == []
