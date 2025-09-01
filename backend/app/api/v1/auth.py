from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas.auth import LoginRequest, LoginResponse
from app.core.security import authenticate_user, create_jwt_token
from app.core.config import settings

router = APIRouter()

@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest):
    if not authenticate_user(data.username, data.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_jwt_token({"sub": data.username})
    return LoginResponse(access_token=token, token_type="bearer")
