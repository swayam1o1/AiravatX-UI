"""
Remote Control Routes
API endpoints for robot movement control
File: backend/app/routes/control.py
"""

from fastapi import APIRouter, HTTPException
from typing import Optional
from ..models.control import ControlCommand, RobotStatus
from ..services.control_service import ControlService

router = APIRouter(prefix="/control", tags=["control"])

# Initialize service
control_service = ControlService()


@router.get("/status")
async def get_status() -> RobotStatus:
    """Get current robot control status"""
    return control_service.get_status()


@router.post("/move")
async def move_robot(command: ControlCommand):
    """Send movement command to robot"""
    try:
        control_service.set_command(command)
        return {
            "status": "success",
            "command": command.command,
            "velocity": control_service.get_velocity(),
            "timestamp": control_service.get_timestamp()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/mode")
async def set_mode(mode: str):
    """Switch between manual and autonomous mode"""
    if mode not in ["manual", "auto"]:
        raise HTTPException(status_code=400, detail="Invalid mode. Use 'manual' or 'auto'")
    
    control_service.set_mode(mode)
    return {"status": "success", "mode": mode}


@router.post("/emergency_stop")
async def emergency_stop():
    """Emergency stop - immediately halt robot"""
    control_service.emergency_stop()
    return {"status": "emergency_stop", "timestamp": control_service.get_timestamp()}


@router.post("/reset")
async def reset_robot():
    """Reset robot to initial position"""
    control_service.reset()
    return {"status": "reset_complete"}


@router.get("/speed")
async def get_speed():
    """Get current speed settings"""
    return control_service.get_speed_info()


@router.post("/speed")
async def set_speed(speed: float):
    """Set movement speed (0.0 to 1.0)"""
    if speed < 0 or speed > 1.0:
        raise HTTPException(status_code=400, detail="Speed must be between 0.0 and 1.0")
    
    control_service.set_speed(speed)
    return {"status": "success", "speed": speed}