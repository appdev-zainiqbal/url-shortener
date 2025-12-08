from sqlalchemy.orm import Session 
from sqlalchemy.exc import IntegrityError
from . import models, utils , auth


def create_user(db:Session , email : str, password:str):
    try:
        hashed = auth.hash_password(password)
        user = models.User(email=email, hashed_password = hashed)
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    except IntegrityError as e:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        raise

def get_user_by_email(db:Session, email:str):
    return db.query(models.User).filter(models.User.email == email).first()

def get_user_by_id(db:Session, user_id:int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def create_url(db:Session, original_url : str , user_id:int, custom_code:str = None):
    try:
        short_code = custom_code or utils.generate_short_code()
        url = models.URL(original_url= original_url, short_code = short_code, user_id = user_id)
        db.add(url)
        db.commit()
        db.refresh(url)
        return url
    except IntegrityError as e:
        db.rollback()
        # If duplicate short_code, try generating new one (if not custom)
        if custom_code:
            raise ValueError(f"Short code '{custom_code}' already exists")
        # Regenerate and retry once for auto-generated codes
        short_code = utils.generate_short_code()
        url = models.URL(original_url= original_url, short_code = short_code, user_id = user_id)
        db.add(url)
        db.commit()
        db.refresh(url)
        return url

def get_url_by_code(db:Session, short_code:str):
    return db.query(models.URL).filter(models.URL.short_code == short_code).first()

def get_user_urls(db:Session, user_id :int):
    return db.query(models.URL).filter(models.URL.user_id == user_id).all()