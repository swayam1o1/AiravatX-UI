import random

def generate_battery_data():
    """
    Generates mock battery data.

    Returns:
        dict: A dictionary containing battery level and status
            - level (int): Battery level between 20 and 100
            - status (str): Either "charging" or "discharging"
    """
    level = random.randint(20, 100)
    status = random.choice(["charging", "discharging"])

    return {
        "level": level,
        "status": status
    }
