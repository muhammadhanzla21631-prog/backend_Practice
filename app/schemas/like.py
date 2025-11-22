from pydantic import BaseModel

class LikeBase(BaseModel):
    value: int  # 1 = like, -1 = dislike

class LikeCreate(LikeBase):
    pass

class LikeOut(LikeBase):
    id: int
    user_id: int
    post_id: int

    class Config:
        orm_mode = True
