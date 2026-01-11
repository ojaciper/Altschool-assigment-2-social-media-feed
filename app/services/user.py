from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hashed_password



class UserServices:
    @staticmethod
    def get_user_by_emaiUsername(db:Session,identifer:str):
        return db.query(User).filter(User.email==identifer).first()
        
    @staticmethod 
    def create_user(db:Session, user_data:UserCreate):
        new_user = User(
            username = user_data.username,
            email = user_data.email,
            password_hash= hashed_password(user_data.password),
            bio = user_data.bio,
            role = user_data.role,
            avatar_url = user_data.avatar_url
        )
        db.add(new_user)
        db.flush()
        db.refresh(new_user)
        return new_user