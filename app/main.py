from fastapi import FastAPI
from app.core.config import get_settings

settings = get_settings()

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url = f"{settings.API_PREFIX}/openapi.json",
    docs_url = "/docs",
    redoc_url = "/redoc",
)

@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.PROJECT_NAME}!", 
        "status" : "success",
        "environment" : settings.ENV,
    }

