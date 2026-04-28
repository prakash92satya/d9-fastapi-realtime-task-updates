from app.websocket.manager import manager

tasks_db = {}

async def update_task_status(task_id: int, status: str):
    tasks_db[task_id] = status

    # Broadcast update
    await manager.broadcast(f"Task {task_id} updated to {status}")

    return {"task_id": task_id, "status": status}