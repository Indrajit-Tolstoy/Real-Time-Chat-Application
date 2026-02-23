from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Depends
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import Message
from ..websocket_manager import manager
from ..auth import SECRET_KEY, ALGORITHM

router = APIRouter()

@router.websocket("/ws/{room_id}")
async def websocket_endpoint(
    websocket: WebSocket,
    room_id: int,
    token: str,
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload.get("sub"))
    except JWTError:
        await websocket.close(code=1008)
        return

    await manager.connect(websocket, room_id)

    try:
        while True:
            data = await websocket.receive_text()

            message = Message(
                sender_id=user_id,
                room_id=room_id,
                content=data
            )
            db.add(message)
            db.commit()

            await manager.broadcast(
                f"User {user_id}: {data}",
                room_id
            )

    except WebSocketDisconnect:
        manager.disconnect(websocket, room_id)
