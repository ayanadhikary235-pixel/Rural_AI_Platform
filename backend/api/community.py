
from fastapi import APIRouter

router = APIRouter()

@router.post("/share")
def share(post: dict):
    return {"status": "shared", "post": post}
