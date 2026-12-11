import json
import random
import time

RESTAURANTS = ["Pasta Palace", "Sushi Spot", "Burger Barn", "Taco Town"]
CITIES = ["Seattle", "Portland", "Denver", "Austin"]

orders = []

for i in range(100):
    order = {
        "order_id": i,
        "restaurant": random.choice(RESTAURANTS),
        "city": random.choice(CITIES),
        "order_value": round(random.uniform(10, 100), 2),
        "delivery_time_minutes": random.randint(10, 60),
    }
    orders.append(order)
    time.sleep(0.2)

with open("orders.json", "w") as f:
    json.dump(orders, f, indent=2)

print(f"Generated {len(orders)} orders -> orders.json")
