from sqlalchemy import Column, Integer, ForeignKey, SmallInteger, UniqueConstraint
from sqlalchemy.orm import relationship
from app.db.database import Base

class Like(Base):
    __tablename__ = "likes"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    value = Column(SmallInteger, nullable=False)  # 1 = like, -1 = dislike

    user = relationship("User", back_populates="likes")
    post = relationship("Post", back_populates="likes")

    __table_args__ = (UniqueConstraint('user_id', 'post_id', name='_user_post_uc'),)
