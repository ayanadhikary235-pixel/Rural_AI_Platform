import time
import requests
import random

API = "http://localhost:8000/iot"

while True:
    data = {
        "moisture": random.uniform(20, 60),
        "temperature": random.uniform(18, 40)
    }
    requests.post(API, json=data)
    time.sleep(300)
