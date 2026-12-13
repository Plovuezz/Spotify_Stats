from fastapi import APIRouter, FastAPI

from app.routers import health

app = FastAPI(title='Spotify Stats')

api_v1_router = APIRouter(prefix='/api/v1')

app.include_router(health.router)
