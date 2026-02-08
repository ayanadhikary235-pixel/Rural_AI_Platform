from fastapi import APIRouter
from core.security import hash_password

router = APIRouter()

@router.post("/register")
def register(user: dict):
    user["password"] = hash_password(user["password"])
    return {"message": "User registered", "user": user}
