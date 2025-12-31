from app.models.battery import BatteryStatus
from app.mock_data.battery_generator import generate_battery_data

def get_battery_status():
    """
    Retrieves the current battery status.

    Calls the battery data generator and returns the data as a BatteryStatus instance.

    Returns:
        BatteryStatus: A Pydantic model instance containing battery level and status
    """
    # Get raw battery data from the generator
    battery_data = generate_battery_data()

    # Convert to BatteryStatus model instance
    return BatteryStatus(**battery_data)
