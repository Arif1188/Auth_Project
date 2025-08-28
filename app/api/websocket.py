from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from app.core.notifications import manager
from app.core.security import decode_access_token
from typing import Optional

router = APIRouter(prefix="/ws", tags=["websocket"])

@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(user_id, websocket)
    try:
        while True:
            data = await websocket.receive_text()
            await manager.send_personal_message(f"Received: {data}", user_id)
    except WebSocketDisconnect:
        manager.disconnect(user_id, websocket)
        
        
@router.get("/ws-info/{user_id}")
def get_ws_info(user_id: int):
    return {"ws_url": f"ws://localhost:8000/ws/{user_id}"}
