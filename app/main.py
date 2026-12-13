"""CivicConnect backend entry point (FastAPI modular monolith)."""

from fastapi import FastAPI

from app.core.config import settings

app = FastAPI(
    title="CivicConnect API",
    description="Smart Citizen Reporting & Engagement Platform - REST API",
    version="0.1.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
)


@app.get("/api/health", tags=["system"])
def health() -> dict[str, str]:
    """Liveness probe used by developers and CI."""
    return {"status": "ok", "environment": settings.app_env}
