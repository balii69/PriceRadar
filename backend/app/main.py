from fastapi import FastAPI
from app.core.config import settings
from app.api import health, goals, search
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title=settings.APP_NAME,
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # devben bármi jöhet; élesben szűkítsd
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(health.router, prefix="/health", tags=["health"])
app.include_router(goals.router, prefix="/goals", tags=["goals"])
app.include_router(search.router, prefix="/search", tags=["search"])
