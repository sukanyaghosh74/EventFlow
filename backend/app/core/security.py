from app.core.config import settings
import jwt
from datetime import datetime, timedelta

def authenticate_user(username: str, password: str) -> bool:
    return username == settings.ADMIN_USERNAME and password == settings.ADMIN_PASSWORD

def create_jwt_token(data: dict) -> str:
    to_encode = data.copy()
    to_encode.update({"exp": datetime.utcnow() + timedelta(hours=12)})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm="HS256")

def verify_ws_auth(api_key: str, token: str) -> bool:
    if api_key and api_key == settings.INGEST_API_KEY:
        return True
    if token:
        try:
            payload = jwt.decode(token, settings.JWT_SECRET, algorithms=["HS256"])
            return True
        except Exception:
            return False
    return False
