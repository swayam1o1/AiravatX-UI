"""
Trash Models
Data models for trash level monitoring
File: backend/app/models/trash.py
"""

from pydantic import BaseModel
from typing import Optional


class TrashLevel(BaseModel):
    """Current trash level information"""
    capacity_percent: float  # 0-100
    weight_kg: float
    is_full: bool
    fill_rate_per_minute: float
    estimated_time_to_full: Optional[int]  # minutes


class TrashStats(BaseModel):
    """Historical trash statistics"""
    total_collected_kg: float
    last_emptied: str  # ISO timestamp
    empty_count: int
    average_fill_rate: float
    recyclable_percent: float
    non_recyclable_percent: float


class TrashDistribution(BaseModel):
    """Trash type distribution"""
    recyclable_kg: float
    non_recyclable_kg: float
    organic_kg: float
    other_kg: float


class TrashStatus(BaseModel):
    """Complete trash status"""
    level: TrashLevel
    stats: TrashStats
    distribution: TrashDistribution
    timestamp: float
    alert_active: bool
    alert_message: Optional[str]