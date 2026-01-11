
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate, UserRead
from app.api.depens import get_db
from app.services.user import UserServices
from app.schemas.auth import Token, LoginRequest
from app.core.security import create_access_token, verify_hashed_password


router = APIRouter()


@router.post("/signup", response_model=UserRead, status_code=201)
def signup(user_in: UserCreate, db: Session = Depends(get_db)):
    existing_user = UserServices.get_user_by_emaiUsername(db, user_in.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="user already registered")
    try:
        user = UserServices.create_user(db, user_in)
        db.commit()
        return user
    except Exception as e:
        print(e)
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal Server Error") from e
    
@router.post("/login", response_model=Token)
def login(login_data:LoginRequest, db:Session=Depends(get_db)):
    user = UserServices.get_user_by_emaiUsername(db,login_data.email)
    if not user or not verify_hashed_password(login_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Invalide email or password")
    access_token = create_access_token(email=user.email, role=user.role, username=user.username)
    return {
        "access_token":access_token,
        "token_type":"bearer"
    }
    
