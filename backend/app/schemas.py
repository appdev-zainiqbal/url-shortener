from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email:str 
    password:str

class UserOut(BaseModel):
    id:int
    email:str
    created_at: datetime

    class Config:
        orm_mode = True

class UrlCreate(BaseModel):
    original_url:str
    custom_code: Optional[str] = None

class UrlOut(BaseModel):
    id:int 
    short_code:str
    original_url:str
    clicks:int
    created_at: datetime  
    user_id: int

    class Config:
        orm_mode = True