"""
Main Application
FastAPI application with all routes and WebSocket endpoints
File: backend/app/main.py

"""

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

# Import existing routes
from .routes import battery, control, map, trash

# Import WebSocket handlers
from .websocket.connection_manager import ConnectionManager
from .websocket.control_ws import control_websocket_endpoint
from .websocket.trash_ws import trash_websocket_endpoint

app = FastAPI(
    title="AiravatX Backend API",
    description="LIDAR-based Autonomous Cleaning Robot Backend",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== INCLUDE ROUTERS =====
#app.include_router(battery.router, prefix="/api")
app.include_router(control.router, prefix="/api")  # Control routes
#app.include_router(map.router, prefix="/api")
app.include_router(trash.router, prefix="/api")    # Trash routes

# ===== WEBSOCKET ENDPOINTS =====

@app.websocket("/ws/control")
async def websocket_control(websocket: WebSocket):
    """WebSocket endpoint for remote control"""
    await control_websocket_endpoint(websocket)


@app.websocket("/ws/trash")
async def websocket_trash(websocket: WebSocket):
    """WebSocket endpoint for trash monitoring"""
    await trash_websocket_endpoint(websocket)


# If you have existing WebSocket endpoints for battery, map, etc., keep them:
# @app.websocket("/ws/battery")
# async def websocket_battery(websocket: WebSocket):
#     await battery_websocket_endpoint(websocket)


# ===== ROOT ENDPOINTS =====

@app.get("/")
def root():
    return {
        "message": "AiravatX Backend API",
        "version": "1.0.0",
        "modules": {
            "battery": "/api/battery",
            "control": "/api/control",
            "map": "/api/map",
            "trash": "/api/trash"
        },
        "websockets": {
            "control": "/ws/control",
            "trash": "/ws/trash"
        },
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "modules": ["battery", "control", "map", "trash"]
    }


# ===== STARTUP EVENT =====

@app.on_event("startup")
async def startup_event():
    print("=" * 50)
    print("AiravatX Backend Started")
    print("=" * 50)
    print("API Documentation: http://localhost:8000/docs")
    print("WebSocket Endpoints:")
    print("  - Control: ws://localhost:8000/ws/control")
    print("  - Trash:   ws://localhost:8000/ws/trash")
    print("=" * 50)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)