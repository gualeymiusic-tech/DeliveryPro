from fastapi import APIRouter, Depends
from app.schemas.user_schema import UserRegisterRequest, UserLoginRequest, UserResponse, TokenResponse
from app.services.auth_service import AuthService
from app.database.session import get_db

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])

@router.post("/register", response_model=UserResponse)
def register(req: UserRegisterRequest, db = Depends(get_db)):
    user = AuthService.register_user(db, req.email, req.password, req.phone, req.first_name, req.last_name, req.role)
    return user

@router.post("/login", response_model=TokenResponse)
def login(req: UserLoginRequest, db = Depends(get_db)):
    user = AuthService.authenticate_user(db, req.email, req.password)
    tokens = AuthService.create_tokens(user)
    return tokens
