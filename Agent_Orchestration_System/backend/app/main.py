from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.agent_routes import router as agent_router

app = FastAPI(
    title=settings.APP_NAME,
    description="Multi-Agent AI Orchestration Platform",
    version="0.2.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:8501",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent_router)


@app.get("/")
async def root():
    return {
        "application": settings.APP_NAME,
        "status": "running",
        "version": "0.2.0",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "api": "online",
        "database": "not_connected",
        "redis": "not_connected",
        "agents": "initialized",
    }


@app.get("/api/v1/system/info")
async def system_info():
    return {
        "name": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "version": "0.2.0",
        "supported_providers": ["openai", "anthropic"],
        "frontend": ["streamlit", "react"],
    }
