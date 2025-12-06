from fastapi import FastAPI , Depends, HTTPException , status
from sqlalchemy.orm import Session
from . import models, schemas , crud , auth ,database
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title =  "URL Shortener API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# dependency 

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# -------Auth Endpoints -------

@app.post('/auth/register', response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, email= user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db , email=user.email, password = user.password)

@app.post('/auth/login')
def login(user: schemas.UserCreate, db : Session= Depends(get_db)):
    db_user = crud.get_user_by_email(db, email = user.email)
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail = "Invalid credentials")
    token = auth.create_access_token(data={'sub': db_user.id})
    return {"access_token": token, "token_type":"bearer"}


# ------- URL Endpoints -------

@app.post('/urls/', response_model=schemas.UrlOut)
def create_url(url: schemas.UrlCreate, db: Session = Depends(get_db), user_id: int = 1):
    return crud.create_url(db, original_url = url.original_url, user_id = user_id, custom_code = url.custom_code)

@app.get('/urls/{short_code}', response_model=schemas.UrlOut)
def redirect_url(short_code:str, db : Session = Depends(get_db)):
    db_url = crud.get_url_by_code(db, short_code= short_code)
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    db_url.clicks += 1
    db.commit()
    return {"original_url" : db_url.original_url}

@app.get("/urls",response_model=list[schemas.UrlOut])
def get_user_urls(db: Session = Depends(get_db), user_id: int = 1   ):
    return crud.get_user_urls(db, user_id = user_id)