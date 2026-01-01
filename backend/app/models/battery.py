from pydantic import BaseModel

class BatteryStatus(BaseModel):
    """
    Represents the battery status of a device.

    Attributes:
        level (int): Battery level percentage (0-100)
        status (str): Current battery status (e.g., "charging", "discharging")
    """
    level: int
    status: str
