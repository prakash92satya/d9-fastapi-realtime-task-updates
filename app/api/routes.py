from fastapi import APIRouter
from app.services.task_service import update_task_status

router = APIRouter()

@router.post("/tasks/{task_id}")
async def update_task(task_id: int, status: str):
    return await update_task_status(task_id, status)