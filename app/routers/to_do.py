from fastapi import APIRouter

from app.service import to_do as to_do_service

router = APIRouter()

@router.get("/tasks")
def get_tasks():
    return 