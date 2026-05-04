from app.websocket.manager import manager
import json

async def broadcast_task_update(task_id: int, status: str):
    payload = {
        "event": "TASK_UPDATED",
        "task_id": task_id,
        "status": status
    }

    await manager.broadcast(json.dumps(payload))