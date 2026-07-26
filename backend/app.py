"""
FastAPI Backend Application
Main application file for Resume Screening System
"""
import sys
from pathlib import Path

# Add parent directory to path so we can import from config and modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn

from backend.routes.api import router as api_router
from config.config import API_HOST, API_PORT, API_RELOAD

# Create FastAPI app
app = FastAPI(
    title="Resume Screening API",
    description="AI-Powered Resume Screening and Candidate Shortlisting System",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(api_router, prefix="/api", tags=["Resume Screening"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Resume Screening API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/health"
    }


@app.get("/health")
async def health():
    """Simple health check"""
    return {"status": "healthy"}


# Error handlers
@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"error": "Resource not found"}
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error", "detail": str(exc)}
    )


if __name__ == "__main__":
    uvicorn.run(
        "app:app",
        host=API_HOST,
        port=API_PORT,
        reload=API_RELOAD
    )
