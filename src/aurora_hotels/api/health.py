
"""REST endpoints for application health."""

from fastapi import APIRouter
from pydantic import BaseModel

# APIRouter groups related REST endpoints.
# Similar in purpose to a Spring REST controller.
router = APIRouter(tags=["Health"])


class HealthResponse(BaseModel):
    """Response contract for the health endpoint."""

    status: str
    service: str


@router.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    """Return the application health status."""

    return HealthResponse(
        status="UP",
        service="aurora-hotels",
    )
