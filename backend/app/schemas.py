from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email:str 
    password:str

class UserOut(BaseModel):
    id:int
    email:str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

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

    model_config = ConfigDict(from_attributes=True)


class ClickOut(BaseModel):
    id:int
    url_id:int
    user_agent:str
    ip_address:str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)