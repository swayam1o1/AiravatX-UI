"""
Control Service
Business logic for robot movement control and simulation
File: backend/app/services/control_service.py
"""

import time
import math
from ..models.control import ControlCommand, RobotPose, Velocity, RobotStatus


class ControlService:
    """Service for handling robot control logic and simulation"""
    
    def __init__(self):
        self.pose = RobotPose(x=0.0, y=0.0, theta=0.0)
        self.velocity = Velocity(linear=0.0, angular=0.0)
        self.current_command = "stop"
        self.connection_status = "connected"
        self.mode = "manual"
        self.battery_level = 100.0
        self.speed_multiplier = 0.5  # Default speed
        self.max_linear_speed = 0.5  # m/s
        self.max_angular_speed = 1.0  # rad/s
        self.last_update = time.time()
        self.is_emergency_stopped = False
        
    def set_command(self, command: ControlCommand):
        """Process control command and update velocity"""
        if self.is_emergency_stopped:
            return
            
        self.current_command = command.command
        speed = command.speed if command.speed is not None else self.speed_multiplier
        
        if command.command == "forward":
            self.velocity.linear = self.max_linear_speed * speed
            self.velocity.angular = 0.0
        elif command.command == "backward":
            self.velocity.linear = -self.max_linear_speed * speed
            self.velocity.angular = 0.0
        elif command.command == "left":
            self.velocity.linear = 0.0
            self.velocity.angular = self.max_angular_speed * speed
        elif command.command == "right":
            self.velocity.linear = 0.0
            self.velocity.angular = -self.max_angular_speed * speed
        elif command.command == "stop":
            self.velocity.linear = 0.0
            self.velocity.angular = 0.0
        elif command.command == "custom" and command.velocity:
            self.velocity.linear = max(-self.max_linear_speed, 
                                      min(self.max_linear_speed, command.velocity.linear))
            self.velocity.angular = max(-self.max_angular_speed, 
                                       min(self.max_angular_speed, command.velocity.angular))
    
    def update(self):
        """Update robot pose based on velocity (differential drive kinematics)"""
        current_time = time.time()
        dt = current_time - self.last_update
        self.last_update = current_time
        
        # Update pose using differential drive equations
        if abs(self.velocity.angular) < 0.001:
            # Straight line motion
            self.pose.x += self.velocity.linear * math.cos(self.pose.theta) * dt
            self.pose.y += self.velocity.linear * math.sin(self.pose.theta) * dt
        else:
            # Arc motion
            radius = self.velocity.linear / self.velocity.angular
            dtheta = self.velocity.angular * dt
            
            self.pose.x += radius * (math.sin(self.pose.theta + dtheta) - math.sin(self.pose.theta))
            self.pose.y += radius * (-math.cos(self.pose.theta + dtheta) + math.cos(self.pose.theta))
            self.pose.theta += dtheta
        
        # Normalize theta to [-pi, pi]
        self.pose.theta = math.atan2(math.sin(self.pose.theta), math.cos(self.pose.theta))
        
        # Simulate battery drain
        if self.velocity.linear != 0 or self.velocity.angular != 0:
            self.battery_level = max(0, self.battery_level - 0.001)
    
    def get_status(self) -> RobotStatus:
        """Get current robot status"""
        self.update()
        return RobotStatus(
            pose=self.pose,
            velocity=self.velocity,
            current_command=self.current_command,
            connection_status=self.connection_status,
            timestamp=time.time(),
            battery_level=round(self.battery_level, 2),
            mode=self.mode,
            is_emergency_stopped=self.is_emergency_stopped
        )
    
    def set_mode(self, mode: str):
        """Set robot mode"""
        self.mode = mode
        if mode == "auto":
            self.current_command = "auto_navigation"
    
    def emergency_stop(self):
        """Emergency stop robot"""
        self.velocity.linear = 0.0
        self.velocity.angular = 0.0
        self.current_command = "emergency_stop"
        self.is_emergency_stopped = True
        self.connection_status = "emergency_stop"
    
    def reset(self):
        """Reset robot to initial state"""
        self.pose = RobotPose(x=0.0, y=0.0, theta=0.0)
        self.velocity = Velocity(linear=0.0, angular=0.0)
        self.current_command = "stop"
        self.battery_level = 100.0
        self.is_emergency_stopped = False
        self.connection_status = "connected"
    
    def set_speed(self, speed: float):
        """Set speed multiplier"""
        self.speed_multiplier = max(0.0, min(1.0, speed))
    
    def get_velocity(self):
        """Get current velocity"""
        return {
            "linear": self.velocity.linear,
            "angular": self.velocity.angular
        }
    
    def get_timestamp(self):
        """Get current timestamp"""
        return time.time()
    
    def get_speed_info(self):
        """Get speed information"""
        return {
            "current_speed": self.speed_multiplier,
            "max_linear_speed": self.max_linear_speed,
            "max_angular_speed": self.max_angular_speed
        }