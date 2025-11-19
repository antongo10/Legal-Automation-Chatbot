from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.core.logging import configure_logging
from app.core.config import settings
from app.api.v1.health import router as health_router
from app.api.v1.webhooks import router as webhooks_router

app = FastAPI(
    title="UAE Legal Automation Chatbot",
    version="0.1.0",
    description="Multilingual chatbot for UAE business law and compliance."
)

configure_logging()

# Include routers
app.include_router(health_router, prefix="/api/v1")
app.include_router(webhooks_router, prefix="/api/v1")


@app.get("/")
async def root():
    return JSONResponse({
        "name": settings.APP_NAME,
        "env": settings.ENV,
        "docs": "/docs",
        "health": "/api/v1/health"
    })