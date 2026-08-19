from app.models.user import User
from app.core.exceptions import UserNotFound

class UserService:
    @staticmethod
    def get_user(db, user_id: str):
        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise UserNotFound()
        return user
    
    @staticmethod
    def update_user(db, user_id: str, **kwargs):
        user = UserService.get_user(db, user_id)
        for key, value in kwargs.items():
            if value is not None and hasattr(user, key):
                setattr(user, key, value)
        db.commit()
        db.refresh(user)
        return user
