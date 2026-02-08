from fastapi import APIRouter

router = APIRouter()

@router.get("/prices")
def prices(crop: str):
    return {"crop": crop, "price": 2100, "unit": "INR/quintal"}
