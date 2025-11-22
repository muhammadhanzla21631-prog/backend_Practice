from pydantic import BaseModel, Field
from typing import Optional, List

class PostBase(BaseModel):
    title: str = Field(..., max_length=200)
    content: str
    image_url: Optional[str] = ""

class PostCreate(PostBase):
    pass

class PostUpdate(BaseModel):
    title: Optional[str]
    content: Optional[str]
    image_url: Optional[str]

class PostOut(PostBase):
    id: int
    author_id: int
    created_at: str
    likes_count: int
    dislikes_count: int
    tags: List[str] = []

    class Config:
        orm_mode = True
