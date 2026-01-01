"""
Trash WebSocket Handler
Real-time updates for trash level monitoring
File: backend/app/websocket/trash_ws.py
"""

from fastapi import WebSocket, WebSocketDisconnect
import asyncio
from ..services.trash_service import TrashService


class TrashWebSocketManager:
    """Manager for trash WebSocket connections"""
    
    def __init__(self):
        self.active_connections: list[WebSocket] = []
        self.trash_service = TrashService()
    
    async def connect(self, websocket: WebSocket):
        """Accept new WebSocket connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
    
    def disconnect(self, websocket: WebSocket):
        """Remove WebSocket connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
    
    async def broadcast(self, message: dict):
        """Broadcast message to all connected clients"""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                disconnected.append(connection)
        
        # Clean up disconnected clients
        for connection in disconnected:
            self.disconnect(connection)
    
    async def handle_trash_websocket(self, websocket: WebSocket):
        """Handle trash WebSocket connection"""
        await self.connect(websocket)
        
        try:
            # Send initial status
            status = self.trash_service.get_status()
            await websocket.send_json(status.dict())
            
            # Start update task
            update_task = asyncio.create_task(self._send_updates())
            
            # Listen for messages (if any)
            while True:
                try:
                    data = await websocket.receive_text()
                    # Handle any client messages here if needed
                except asyncio.TimeoutError:
                    continue
        
        except WebSocketDisconnect:
            self.disconnect(websocket)
            update_task.cancel()
        except Exception as e:
            print(f"WebSocket error: {e}")
            self.disconnect(websocket)
    
    async def _send_updates(self):
        """Send periodic updates to all clients"""
        while True:
            try:
                status = self.trash_service.get_status()
                await self.broadcast(status.dict())
                await asyncio.sleep(1.0)  # 1 Hz update rate
            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Update error: {e}")
                await asyncio.sleep(1)


# Global manager instance
trash_ws_manager = TrashWebSocketManager()


async def trash_websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for trash updates"""
    await trash_ws_manager.handle_trash_websocket(websocket)