"""
Control WebSocket Handler
Real-time updates for robot control
File: backend/app/websocket/control_ws.py
"""

from fastapi import WebSocket, WebSocketDisconnect
import asyncio
import json
from ..services.control_service import ControlService
from ..models.control import ControlCommand


class ControlWebSocketManager:
    """Manager for control WebSocket connections"""
    
    def __init__(self):
        self.active_connections: list[WebSocket] = []
        self.control_service = ControlService()
    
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
    
    async def handle_control_websocket(self, websocket: WebSocket):
        """Handle control WebSocket connection"""
        await self.connect(websocket)
        
        try:
            # Send initial status
            status = self.control_service.get_status()
            await websocket.send_json(status.dict())
            
            # Start update task
            update_task = asyncio.create_task(self._send_updates())
            
            # Listen for commands
            while True:
                data = await websocket.receive_text()
                try:
                    command_data = json.loads(data)
                    command = ControlCommand(**command_data)
                    self.control_service.set_command(command)
                except Exception as e:
                    await websocket.send_json({
                        "error": str(e),
                        "message": "Invalid command format"
                    })
        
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
                status = self.control_service.get_status()
                await self.broadcast(status.dict())
                await asyncio.sleep(0.05)  # 20 Hz update rate
            except asyncio.CancelledError:
                break
            except Exception as e:
                print(f"Update error: {e}")
                await asyncio.sleep(1)


# Global manager instance
control_ws_manager = ControlWebSocketManager()


async def control_websocket_endpoint(websocket: WebSocket):
    """WebSocket endpoint for control updates"""
    await control_ws_manager.handle_control_websocket(websocket)