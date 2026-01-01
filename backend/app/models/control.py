"""
Control Models
Data models for robot control
File: backend/app/models/control.py
"""

from pydantic import BaseModel
from typing import Optional, Literal


class RobotPose(BaseModel):
    """Robot position and orientation"""
    x: float  # meters
    y: float  # meters
    theta: float  # radians


class Velocity(BaseModel):
    """Robot velocity"""
    linear: float  # m/s
    angular: float  # rad/s


class ControlCommand(BaseModel):
    """Command to control robot movement"""
    command: Literal["forward", "backward", "left", "right", "stop", "custom"]
    speed: Optional[float] = 0.5  # 0.0 to 1.0
    velocity: Optional[Velocity] = None


class RobotStatus(BaseModel):
    """Complete robot status"""
    pose: RobotPose
    velocity: Velocity
    current_command: str
    connection_status: str
    timestamp: float
    battery_level: float
    mode: str
    is_emergency_stopped: bool = False
