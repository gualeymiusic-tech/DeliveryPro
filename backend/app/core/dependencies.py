from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from app.core.security import SecurityUtils
from app.database.session import get_db

security = HTTPBearer()

async def get_current_user(credentials: HTTPBearer = Depends(security), db = Depends(get_db)):
    token = credentials.credentials
    payload = SecurityUtils.verify_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return payload.get("sub")
