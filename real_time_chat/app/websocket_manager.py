# from fastapi import WebSocket

# class ConnectionManager:
#     def __init__(self):
#         self.active_connections = {}

#     async def connect(self, user_id: int, websocket: WebSocket):
#         await websocket.accept()
#         self.active_connections[user_id] = websocket

#     def disconnect(self, user_id: int):
#         if user_id in self.active_connections:
#             del self.active_connections[user_id]

#     async def send_message(self, user_id: int, message: str):
#         if user_id in self.active_connections:
#             await self.active_connections[user_id].send_text(message)

# manager = ConnectionManager()



from fastapi import WebSocket
from typing import Dict, List

class ConnectionManager:
    def __init__(self):
        # room_id -> list of websockets
        self.active_connections: Dict[int, List[WebSocket]] = {}

        # user_id -> websocket (for private messaging / presence)
        self.user_connections: Dict[int, WebSocket] = {}

    async def connect(self, user_id: int, room_id: int, websocket: WebSocket):
        await websocket.accept()

        # store user connection
        self.user_connections[user_id] = websocket

        # store room connection
        if room_id not in self.active_connections:
            self.active_connections[room_id] = []

        self.active_connections[room_id].append(websocket)

    def disconnect(self, user_id: int, room_id: int):
        if user_id in self.user_connections:
            del self.user_connections[user_id]

        if room_id in self.active_connections:
            self.active_connections[room_id] = [
                ws for ws in self.active_connections[room_id]
                if ws.client_state.name == "CONNECTED"
            ]

    async def send_private_message(self, user_id: int, message: str):
        if user_id in self.user_connections:
            await self.user_connections[user_id].send_text(message)

    async def broadcast_to_room(self, room_id: int, message: str):
        if room_id in self.active_connections:
            for connection in self.active_connections[room_id]:
                await connection.send_text(message)

manager = ConnectionManager()
