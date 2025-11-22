from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserBase(BaseModel):
    username: str = Field(..., max_length=50)
    email: EmailStr
    bio: Optional[str] = ""
    avatar_url: Optional[str] = ""

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    bio: Optional[str]
    avatar_url: Optional[str]

class UserOut(UserBase):
    id: int
    created_at: str

    class Config:
        orm_mode = True
