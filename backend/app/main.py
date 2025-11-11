"""
Nông Trí AI - Backend REST API
Pure API server without HTML rendering
"""
import os
import sys
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.config import settings
from api import diagnosis, chatbot, weather, auth, conversations
from database import init_db

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="REST API for plant disease diagnosis, AI chatbot, and weather forecasting"
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database on application startup"""
    init_db()

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix=f"{settings.API_V1_PREFIX}/auth", tags=["authentication"])
app.include_router(conversations.router, prefix=settings.API_V1_PREFIX, tags=["conversations"])
app.include_router(diagnosis.router, prefix=settings.API_V1_PREFIX, tags=["diagnosis"])
app.include_router(chatbot.router, prefix=settings.API_V1_PREFIX, tags=["chatbot"])
app.include_router(weather.router, prefix=settings.API_V1_PREFIX, tags=["weather"])

@app.get("/")
async def root():
    """API root endpoint"""
    return {
        "message": "Nông Trí AI Backend API",
        "version": settings.APP_VERSION,
        "endpoints": {
            "diagnosis": f"{settings.API_V1_PREFIX}/diagnosis",
            "chatbot": f"{settings.API_V1_PREFIX}/chatbot",
            "weather": f"{settings.API_V1_PREFIX}/weather"
        },
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
