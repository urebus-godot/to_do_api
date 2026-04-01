from app.routers import to_do

from fastapi import FastAPI

app = FastAPI()

app.include_router(to_do.router, "/api", tags=["tasks"])