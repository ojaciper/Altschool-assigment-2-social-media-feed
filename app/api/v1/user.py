from fastapi import APIRouter, Depends, HTTPException, status
from app.api.depens import get_current_user, get_db
from sqlalchemy.orm import Session
from app.services.user import UserServices


router = APIRouter()

@router.get("/user/{username}")
def get_username(username:str,db:Session=Depends(get_db), current_user=Depends(get_current_user)):
    user_service = UserServices.get_user_by_sername(db,username)
    if not user_service:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")
    return user_service

@router.post("/user/{usernanme}/follow")
def follow_user(username:str, db:Session=Depends(get_db), current_user=Depends(get_current_user)):
    user_service = UserServices.follow(db, username, current_user)
    if user_service == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if user_service == "you_can_follow_self":
        raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED, detail="You can not follow self")
    if user_service == "you_already_follow":
        raise HTTPException(status_code=status.HTTP_405_METHOD_NOT_ALLOWED, detail="you are already following this user")
    db.commit()
    return {
        "msg":"success"
    }
    