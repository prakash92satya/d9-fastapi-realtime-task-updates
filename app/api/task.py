from fastapi import APIRouter
from app.services.notifier import broadcast_task_update

router = APIRouter()

@router.post("/tasks/update")
async def update_task(task_id: int, status: str):
    # simulate DB update
    await broadcast_task_update(task_id, status)

    return {
        "message": "Task updated successfully",
        "task_id": task_id,
        "status": status
    }