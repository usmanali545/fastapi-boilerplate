from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import health, items

app = FastAPI(
    title="FastAPI Demo",
    description="A modern FastAPI application",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, tags=["Health"])
app.include_router(items.router, prefix="/items", tags=["Items"])


@app.get("/")
async def root():
    return {"message": "Welcome to FastAPI Demo", "docs": "/docs"}

