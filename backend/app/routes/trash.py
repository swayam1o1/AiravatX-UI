"""
Trash Routes
API endpoints for trash level monitoring
File: backend/app/routes/trash.py
"""

from fastapi import APIRouter, HTTPException
from ..models.trash import TrashStatus
from ..services.trash_service import TrashService

router = APIRouter(prefix="/trash", tags=["trash"])

# Initialize service
trash_service = TrashService()


@router.get("/level")
async def get_trash_level():
    """Get current trash level"""
    return trash_service.get_level()


@router.get("/stats")
async def get_trash_stats():
    """Get trash statistics"""
    return trash_service.get_stats()


@router.get("/distribution")
async def get_trash_distribution():
    """Get trash type distribution"""
    return trash_service.get_distribution()


@router.get("/status")
async def get_trash_status() -> TrashStatus:
    """Get complete trash status"""
    return trash_service.get_status()


@router.post("/empty")
async def empty_trash_bin():
    """Empty the trash bin"""
    try:
        result = trash_service.empty_bin()
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/collection/start")
async def start_collection():
    """Start trash collection"""
    trash_service.set_collection_state(True)
    return {"status": "success", "message": "Trash collection started"}


@router.post("/collection/stop")
async def stop_collection():
    """Stop trash collection"""
    trash_service.set_collection_state(False)
    return {"status": "success", "message": "Trash collection stopped"}


@router.post("/fill_rate")
async def set_fill_rate(rate: float):
    """Set fill rate for testing (percentage per minute)"""
    if rate < 0 or rate > 10:
        raise HTTPException(status_code=400, detail="Fill rate must be between 0 and 10")
    
    trash_service.set_fill_rate(rate)
    return {
        "status": "success",
        "fill_rate_per_minute": trash_service.get_fill_rate()
    }


@router.get("/alerts")
async def get_alerts():
    """Get active alerts"""
    return trash_service.get_alerts()


@router.get("/capacity")
async def get_capacity_info():
    """Get capacity information"""
    return {
        "current_percent": trash_service.get_capacity_percent(),
        "current_weight_kg": trash_service.get_weight_kg(),
        "max_capacity_kg": trash_service.max_capacity_kg,
        "is_full": trash_service.is_full()
    }