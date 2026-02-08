from fastapi import APIRouter

router = APIRouter()

@router.post("/ivr")
def ivr(req: dict):
    return {"message": "Voice/SMS request received"}
