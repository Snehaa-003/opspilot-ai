"""Shared Pydantic response schemas for OpsPilot AI."""

from pydantic import BaseModel, Field


class RootResponse(BaseModel):
    """Response schema for the root service metadata endpoint."""

    name: str = Field(..., description="Application name.")
    status: str = Field(..., description="Current operational status of the service.")


class HealthResponse(BaseModel):
    """Response schema for the API health check endpoint."""

    status: str = Field(..., description="Service health status.")
    application_name: str = Field(..., description="Configured application name.")
    api_version: str = Field(..., description="API semantic version.")


class InvoiceSummary(BaseModel):
    """Placeholder response schema for invoice list items until DB integration."""

    id: str = Field(..., description="Unique invoice identifier.")
    invoice_number: str = Field(..., description="Vendor invoice reference number.")
    vendor_name: str = Field(..., description="Name of the issuing vendor.")
    status: str = Field(..., description="Current invoice processing status.")
