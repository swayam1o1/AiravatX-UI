"""
Trash Service
Business logic for trash level monitoring and simulation
File: backend/app/services/trash_service.py
"""

import time
import random
from datetime import datetime
from ..models.trash import TrashLevel, TrashStats, TrashDistribution, TrashStatus


class TrashService:
    """Service for handling trash monitoring logic and simulation"""
    
    def __init__(self):
        self.capacity_percent = 0.0
        self.weight_kg = 0.0
        self.max_capacity_kg = 20.0
        self._is_full = False
        self.fill_rate_per_minute = 0.5
        self.last_emptied = datetime.now()
        self.empty_count = 0
        self.total_collected_kg = 0.0
        self.recyclable_kg = 0.0
        self.non_recyclable_kg = 0.0
        self.organic_kg = 0.0
        self.other_kg = 0.0
        self.last_update = time.time()
        self.is_collecting = True
        
    def update(self):
        """Update trash level based on simulated collection"""
        current_time = time.time()
        dt = current_time - self.last_update
        self.last_update = current_time
        
        if self.is_collecting and not self._is_full:
            # Simulate trash collection with randomness
            collected = (self.fill_rate_per_minute / 60) * dt * random.uniform(0.8, 1.2)
            self.weight_kg = min(self.max_capacity_kg, self.weight_kg + collected)
            self.capacity_percent = (self.weight_kg / self.max_capacity_kg) * 100
            
            # Distribute trash types
            self.recyclable_kg += collected * 0.4
            self.non_recyclable_kg += collected * 0.35
            self.organic_kg += collected * 0.2
            self.other_kg += collected * 0.05
            
            # Check if full
            if self.capacity_percent >= 95:
                self._is_full = True
                self.is_collecting = False
    
    def empty_bin(self):
        """Empty the trash bin"""
        if self.weight_kg == 0:
            return {
                "status": "error",
                "message": "Bin is already empty"
            }
        
        prev_weight = self.weight_kg
        self.total_collected_kg += self.weight_kg
        self.empty_count += 1
        self.last_emptied = datetime.now()
        
        # Reset current levels
        self.weight_kg = 0.0
        self.capacity_percent = 0.0
        self._is_full = False
        self.is_collecting = True
        
        # Reset distribution
        self.recyclable_kg = 0.0
        self.non_recyclable_kg = 0.0
        self.organic_kg = 0.0
        self.other_kg = 0.0
        
        return {
            "status": "success",
            "message": "Trash bin emptied successfully",
            "weight_emptied_kg": round(prev_weight, 2),
            "timestamp": datetime.now().isoformat()
        }
    
    def get_level(self) -> TrashLevel:
        """Get current trash level"""
        self.update()
        
        estimated_time = None
        if self.is_collecting and not self._is_full and self.fill_rate_per_minute > 0:
            remaining_percent = 100 - self.capacity_percent
            estimated_time = int(remaining_percent / self.fill_rate_per_minute)
        
        return TrashLevel(
            capacity_percent=round(self.capacity_percent, 2),
            weight_kg=round(self.weight_kg, 3),
            is_full=self._is_full,
            fill_rate_per_minute=round(self.fill_rate_per_minute, 3),
            estimated_time_to_full=estimated_time
        )
    
    def get_stats(self) -> TrashStats:
        """Get trash statistics"""
        total_current = (self.recyclable_kg + self.non_recyclable_kg + 
                        self.organic_kg + self.other_kg)
        
        recyclable_percent = 0.0
        non_recyclable_percent = 0.0
        if total_current > 0:
            recyclable_percent = (self.recyclable_kg / total_current) * 100
            non_recyclable_percent = (self.non_recyclable_kg / total_current) * 100
        
        # Calculate average fill rate
        time_since_empty = (datetime.now() - self.last_emptied).total_seconds() / 60
        avg_fill_rate = self.capacity_percent / time_since_empty if time_since_empty > 0 else 0
        
        return TrashStats(
            total_collected_kg=round(self.total_collected_kg, 2),
            last_emptied=self.last_emptied.isoformat(),
            empty_count=self.empty_count,
            average_fill_rate=round(avg_fill_rate, 3),
            recyclable_percent=round(recyclable_percent, 1),
            non_recyclable_percent=round(non_recyclable_percent, 1)
        )
    
    def get_distribution(self) -> TrashDistribution:
        """Get trash type distribution"""
        return TrashDistribution(
            recyclable_kg=round(self.recyclable_kg, 3),
            non_recyclable_kg=round(self.non_recyclable_kg, 3),
            organic_kg=round(self.organic_kg, 3),
            other_kg=round(self.other_kg, 3)
        )
    
    def get_status(self) -> TrashStatus:
        """Get complete trash status"""
        self.update()
        
        alert_active = False
        alert_message = None
        
        if self._is_full:
            alert_active = True
            alert_message = "⚠️ Trash bin is FULL! Please empty immediately."
        elif self.capacity_percent >= 80:
            alert_active = True
            alert_message = f"⚠️ Trash bin is {self.capacity_percent:.0f}% full. Consider emptying soon."
        
        return TrashStatus(
            level=self.get_level(),
            stats=self.get_stats(),
            distribution=self.get_distribution(),
            timestamp=time.time(),
            alert_active=alert_active,
            alert_message=alert_message
        )
    
    def set_collection_state(self, collecting: bool):
        """Enable or disable trash collection"""
        self.is_collecting = collecting and not self._is_full
    
    def set_fill_rate(self, rate: float):
        """Set the fill rate"""
        self.fill_rate_per_minute = max(0, min(10.0, rate))
    
    def get_fill_rate(self):
        """Get current fill rate"""
        return self.fill_rate_per_minute
    
    def get_capacity_percent(self):
        """Get capacity percentage"""
        self.update()
        return round(self.capacity_percent, 2)
    
    def get_weight_kg(self):
        """Get weight in kg"""
        self.update()
        return round(self.weight_kg, 3)
    
    def is_full(self):
        """Check if bin is full"""
        return self._is_full
    
    def get_alerts(self):
        """Get active alerts"""
        self.update()
        alerts = []
        
        if self._is_full:
            alerts.append({
                "level": "critical",
                "message": "Trash bin is FULL!",
                "action_required": "Empty bin immediately"
            })
        elif self.capacity_percent >= 80:
            alerts.append({
                "level": "warning",
                "message": f"Trash bin is {self.capacity_percent:.0f}% full",
                "action_required": "Consider emptying soon"
            })
        
        return {"alerts": alerts, "count": len(alerts)}