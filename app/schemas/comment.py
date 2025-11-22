from pydantic import BaseModel, Field
from typing import Optional, List

class CommentBase(BaseModel):
    content: str

class CommentCreate(CommentBase):
    pass

class CommentUpdate(BaseModel):
    content: Optional[str]

class CommentOut(CommentBase):
    id: int
    author_id: int
    post_id: int
    created_at: str
    tags: List[str] = []

    class Config:
        orm_mode = True
