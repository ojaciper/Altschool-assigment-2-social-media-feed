from pydantic import BaseModel, ConfigDict, EmailStr
from typing import Annotated
from uuid import UUID


class UserBase(BaseModel):
    username:str
    email:EmailStr
    bio:str
    role:str
    avatar_url:str

class UserCreate(UserBase):
    password:str


class UserRead(UserBase):
    id:UUID
    model_config = ConfigDict(from_attributes = True)