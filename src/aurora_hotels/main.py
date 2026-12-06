
"""FastAPI application factory."""

from fastapi import FastAPI

from aurora_hotels.api.health import router as health_router


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""

    # Create the web application.
    application = FastAPI(
        title="Aurora Hotels API",
        description="Hotel REST API and MCP learning project",
        version="0.1.0",
    )

    # Register REST endpoints.
    application.include_router(health_router)

    return application


# ASGI application exposed to the Uvicorn server.
app = create_app()
