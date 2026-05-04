from fastapi import FastAPI
from app.websocket.socket import router as ws_router
from app.api.task import router as task_router

app = FastAPI(title="Realtime Task App")

app.include_router(ws_router)
app.include_router(task_router)