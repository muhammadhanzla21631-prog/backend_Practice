from pydantic import BaseModel
from typing import Optional

class NotificationBase(BaseModel):
    recipient_id: int
    source_user_id: int
    post_or_comment_id: int
    type: str
    read: bool = False

class NotificationOut(NotificationBase):
    id: int
    created_at: str

    class Config:
        orm_mode = True
