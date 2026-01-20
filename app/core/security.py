from typing import Optional
from passlib.context import CryptContext
import jwt
from datetime import datetime, timezone, timedelta
from jwt.exceptions import InvalidTokenError
from app.core.config import settings
from pwdlib import PasswordHash





# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
password_hashed = PasswordHash.recommended()


def hashed_password(passward:str)->str:
    return password_hashed.hash(passward)

def verify_hashed_password(plain_password:str, hashed_password:str)->bool:
    return password_hashed.verify(plain_password, hashed_password)


def create_access_token(email:str, username:str, role:str, expire_delta:Optional[timedelta]=None)-> str:
    
    if expire_delta is None:
        expire = datetime.now(timezone.utc)+timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTE)
    else:
        expire = datetime.now(timezone.utc)+expire_delta
    payload = {
        "sub":email,
        "username":username,
        "role":role,
        "exp":expire
    }
    token = jwt.encode(payload,settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return token

def decode_access_token(token:str)->dict:
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        return payload
    except InvalidTokenError:
        return None