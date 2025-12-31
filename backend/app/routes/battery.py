from fastapi import APIRouter
from app.services.battery_service import get_battery_status

# Create APIRouter instance
router = APIRouter(tags=["battery"])

@router.get("/battery")
async def get_battery():
    """
    Get current battery status

    Returns:
        BatteryStatus: Current battery level and status
    """
    return get_battery_status()
