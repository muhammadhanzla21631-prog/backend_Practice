from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.db.database import Base

class Tag(Base):
    __tablename__ = "tags"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)

    post_tags = relationship("PostTag", back_populates="tag")
    comment_tags = relationship("CommentTag", back_populates="tag")

class PostTag(Base):
    __tablename__ = "post_tags"
    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"), nullable=False)
    tag_id = Column(Integer, ForeignKey("tags.id"), nullable=False)

    post = relationship("Post", back_populates="tags")
    tag = relationship("Tag", back_populates="post_tags")

class CommentTag(Base):
    __tablename__ = "comment_tags"
    id = Column(Integer, primary_key=True, index=True)
    comment_id = Column(Integer, ForeignKey("comments.id"), nullable=False)
    tag_id = Column(Integer, ForeignKey("tags.id"), nullable=False)

    comment = relationship("Comment", back_populates="tags")
    tag = relationship("Tag", back_populates="comment_tags")
