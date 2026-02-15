"""FastAPI application initialization."""
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.core.exceptions import BlogPlatformException
from app.api.v1 import auth, blogs, media


def create_app() -> FastAPI:
    """Create and configure FastAPI application."""
    
    app = FastAPI(
        title="Blog Platform API",
        description="Production-grade blog platform with clean architecture",
        version="1.0.0",
        docs_url="/docs" if settings.DEBUG else None,
        redoc_url="/redoc" if settings.DEBUG else None,
    )
    
    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Exception handlers
    @app.exception_handler(BlogPlatformException)
    async def blog_platform_exception_handler(request: Request, exc: BlogPlatformException):
        """Handle custom application exceptions."""
        return JSONResponse(
            status_code=exc.status_code,
            content={"detail": exc.message}
        )
    
    # Include routers
    app.include_router(auth.router, prefix="/api/v1")
    app.include_router(blogs.router, prefix="/api/v1")
    app.include_router(media.router, prefix="/api/v1")
    
    @app.get("/")
    async def root():
        """Root endpoint."""
        return {"message": "Blog Platform API", "version": "1.0.0"}
    
    @app.get("/health")
    async def health_check():
        """Health check endpoint."""
        return {"status": "healthy"}
    
    return app


app = create_app()
