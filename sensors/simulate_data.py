import random

def get_sensor_data():
    data = {
        "temperature": round(random.uniform(20, 35), 2),
        "ph": round(random.uniform(6.5, 8.5), 2),
        "turbidity": round(random.uniform(1, 10), 2),
        "conductivity": round(random.uniform(100, 500), 2)
    }
    return data
