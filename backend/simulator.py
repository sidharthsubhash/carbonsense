import random


def get_simulated_data():
    return {
        "speed": random.randint(20, 100),
        "rpm": random.randint(1000, 4000),
        "fuel_rate": round(random.uniform(0.5, 2.5), 2)
    }