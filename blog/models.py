from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50))
    email = Column(String(50), unique=True)
    password = Column(String(128))
    
    blogs = relationship("Blog", back_populates="creator")


class Blog(Base):
    __tablename__ = "blogs"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    body = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    
    creator = relationship("User", back_populates="blogs")
