from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from app.utils.websocket import manager
from app.core.config import settings
from app.core.security import verify_ws_auth

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket,
    api_key: str = Query(None),
    token: str = Query(None)
):
    await websocket.accept()
    if not verify_ws_auth(api_key, token):
        await websocket.close(code=1008)
        return
    await manager.connect(websocket)
    try:
        while True:
            data = await manager.receive(websocket)
            if data is None:
                break
    except WebSocketDisconnect:
        manager.disconnect(websocket)
