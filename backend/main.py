from fastapi import APIRouter, FastAPI, Request

from app.api.health import router as health_router

app = FastAPI()

api_router = APIRouter(prefix="/api")

api_router.include_router(health_router)

app.include_router(api_router)
