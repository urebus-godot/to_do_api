from fastapi import FastAPI

from app.routers import to_do

from app.db import Base, engine

app = FastAPI(
    title="TO-DO application", 
    summary="My first API!", 
    description="This is simple to-do manager",
    version="1.0"
    )

app.include_router(to_do.router, prefix="/api/v1", tags=["tasks"])

Base.metadata.create_all(bind=engine)