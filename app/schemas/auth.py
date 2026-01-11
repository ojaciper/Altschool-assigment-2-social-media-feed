from typing import Optional
from pydantic import BaseModel, EmailStr


class Token(BaseModel):
    access_token:str
    token_type:str
    

class LoginRequest(BaseModel):
    email:Optional[EmailStr] = None
    username:Optional[str] = None
    password:str