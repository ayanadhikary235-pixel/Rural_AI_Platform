import requests
from core.config import AI_SERVICE_URL

def get_crop_advice(payload):
    r = requests.post(f"{AI_SERVICE_URL}/infer", json=payload)
    return r.json()
