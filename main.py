import uvicorn
from fastapi import FastAPI

from app.routers import to_do, users_router

from app.db import Base, engine

app = FastAPI(
    title="TO-DO application", 
    summary="My first API!", 
    description="This is simple to-do manager",
    version="1.0"
    )

app.include_router(to_do.router, prefix="/api/v1", tags=["tasks"])
app.include_router(users_router.router, prefix="/api/v1", tags=["users"])

Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)