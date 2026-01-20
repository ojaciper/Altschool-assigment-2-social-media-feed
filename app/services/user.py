from sqlalchemy import or_
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.follow import Follow
from app.models.follow import Follow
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
    
    @staticmethod
    def get_user(db:Session, username:str):
        user = db.query(User).filter(User.email==username).first()
        if not user:
            return None
        return user
    
    @staticmethod
    def get_user_by_sername(db:Session,username:str):
        user =db.query(User).filter(User.username==username).first()
        print(f"================${user}")
        if not user:
            return None
        follower = db.query(Follow).filter(Follow.following_id == user.id).first()
        follower_count = [follower]
        count = len(follower_count)-1
        return {
            'bio': user.bio,
            'avater':user.avatar_url,
            'followers':count
        }
    @staticmethod
    def follow(db:Session,username:str, current_user:any):
        user_to_follow = db.query(User).filter(User.username==username).first()
        user = db.query(User).filter(User.username == current_user.username).first()
        follow_table = db.query(Follow).filter(Follow.follower_id == user.id).first()
        # if follow_table.following_id == user_to_follow.id:
        #     return "you_already_follow"
        # # if follow_table.follower_id==user.id:
        if user.username == username:
            return "you_can_follow_self"
        if not user_to_follow and user:
            return None

        follow =Follow(
            follower_id = user.id,
            following_id = user_to_follow.id  
        )
        db.add(follow)
        db.flush()
        db.refresh(follow)
        return follow
         
        
        
        
    