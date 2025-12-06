from sqlalchemy.orm import Session 
from . import models, utils , auth 

def create_user(db:Session , email : str, password:str):
    hashed = auth.hash_password(password)
    user = models.User(email=email, hashed = hashed)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_email(db:Session, email:str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_url(db:Session, original_url : str , user_id:int, custom_code:str = None):
    short_code = custom_code or utils.generate_short_code()
    url = models.URL(original_url= original_url, short_code = short_code, user_id = user_id)
    db.add(url)
    db.commit()
    db.refresh(url)
    return url

def get_url_by_code(db:Session, short_code:str):
    return db.query(models.URL).filter(models.URL.short_code == short_code).first(0)

def get_user_urls(db:Session, user_id :int):
    return db.query(models.URL).filter(models.URL.user_id == user_id).all()