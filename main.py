"""Main application entry point."""

from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Transaction Filter API",
    description="API for filtering database transactions",
    version="1.0.0"
)

app.include_router(router)
