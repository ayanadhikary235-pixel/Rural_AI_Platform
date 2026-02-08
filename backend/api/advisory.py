from fastapi import APIRouter
from services.ai_gateway import get_crop_advice

router = APIRouter()

@router.post("/crop")
def crop_advisory(data: dict):
    return get_crop_advice(data)
