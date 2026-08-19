from app.models.user import User
from app.core.security import SecurityUtils
from app.core.exceptions import InvalidCredentials, UserAlreadyExists
import uuid

class AuthService:
    @staticmethod
    def register_user(db, email: str, password: str, phone: str, first_name: str, last_name: str, role: str = "client"):
        existing = db.query(User).filter(User.email == email).first()
        if existing:
            raise UserAlreadyExists()
        user = User(
            id=str(uuid.uuid4()),
            email=email,
            password_hash=SecurityUtils.hash_password(password),
            phone=phone,
            first_name=first_name,
            last_name=last_name,
            role=role
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def authenticate_user(db, email: str, password: str):
        user = db.query(User).filter(User.email == email).first()
        if not user or not SecurityUtils.verify_password(password, user.password_hash):
            raise InvalidCredentials()
        return user
    
    @staticmethod
    def create_tokens(user: User):
        return {
            "access_token": SecurityUtils.create_access_token({"sub": user.id}),
            "token_type": "bearer",
            "expires_in": 3600
        }
