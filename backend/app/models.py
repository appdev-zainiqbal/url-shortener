from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime,timezone
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index= True)
    # username = Column(String, unique=True, index= True)
    email = Column(String,unique=True , index = True)
    hashed_password = Column(String)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

    urls = relationship("URL", back_populates="owner")

class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)
    short_code = Column(String, unique = True, index=True)
    original_url = Column(String)
    clicks = Column(Integer, default=0)
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

    owner = relationship("User", back_populates="urls")
    clicks_relation = relationship("Click", back_populates="url", cascade="all, delete-orphan")

class Click(Base):
    __tablename__ = "clicks"

    id = Column(Integer, primary_key=True, index=True)
    url_id = Column(Integer, ForeignKey("urls.id"))
    user_agent = Column(String)
    ip_address = Column(String)
    created_at = Column(DateTime, default=datetime.now(timezone.utc))

    url = relationship("URL", back_populates="clicks_relation")