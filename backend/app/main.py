from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import database
from app.database import engine, Base

# Import routers
from app.routers.book_routes import router as book_router

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Library System API",
    description="Backend service for managing books (Spatial Guide Assignment)",
    version="1.0.0"
)

# CORS (for frontend connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
def root():
    return {
        "message": "📚 Library System API is running",
        "docs": "/docs"
    }

# Include routers
app.include_router(book_router, prefix="/books", tags=["Books"])


# Health check (important for deployment)
@app.get("/health")
def health_check():
    return {"status": "OK"}