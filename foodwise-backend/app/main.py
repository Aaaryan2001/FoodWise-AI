"""
FoodWise API - entry point.

Run from the foodwise-backend folder with:
    uvicorn app.main:app --reload
"""
from fastapi import FastAPI

from app.api.routes import database, health
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Backend for the FoodWise Food Waste Prediction and Redistribution Management System.",
)

# Register route groups here. Future modules (organizations, donations, ...) go in the same way.
app.include_router(health.router)
app.include_router(database.router)


@app.get("/", tags=["Root"])
def root():
    return {"message": "Welcome to the FoodWise API", "docs": "/docs"}
