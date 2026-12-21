"""FastAPI application entry point."""

from fastapi import FastAPI

from app.schemas.version import VersionResponse


app = FastAPI(title="COMP 490 Software Engineering Project", version="1.0")


@app.get("/")
def root() -> dict[str, str]:
    """Welcome users and point them to the starter's useful endpoints."""
    return {
        "message": "Welcome to the COMP 490 Software Engineering Project",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return the basic application health status."""
    return {"status": "ok"}


@app.get("/version")
def get_version() -> VersionResponse:
    """Return the application API version."""
    return VersionResponse(version=app.version)
