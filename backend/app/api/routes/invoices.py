"""Invoice API routes."""

from fastapi import APIRouter, status

from app.schemas.common import InvoiceSummary

router = APIRouter(prefix="/invoices", tags=["Invoices"])


@router.get(
    "",
    response_model=list[InvoiceSummary],
    status_code=status.HTTP_200_OK,
    summary="List invoices",
    description="Returns all invoices. Currently returns an empty list pending database integration.",
)
def list_invoices() -> list[InvoiceSummary]:
    """Return the list of invoices."""
    # TODO: Integrate database persistence and query invoice records from storage.
    return []
