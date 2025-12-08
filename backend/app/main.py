from fastapi import FastAPI , Depends, HTTPException , status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from . import models, schemas , crud , auth ,database, redis_client
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
import os


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize database
    print("Initializing database...")
    database.init_db()
    yield
    # Shutdown: Clean up if needed
    print("Shutting down...")

app = FastAPI(title =  "URL Shortener API", lifespan=lifespan)

# CORS configuration - allow specific origins in production
allowed_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:3000,http://localhost:3001"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Health check endpoint
@app.get("/")
def root():
    return {"message": "URL Shortener API is running", "status": "ok"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "connected"}

# dependency - use get_db from database module
get_db = database.get_db

# JWT Authentication dependency
security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):
    """Extract user from JWT token"""
    if not credentials:
        print("No credentials provided in Authorization header")
        raise HTTPException(
            status_code=401,
            detail="Not authenticated - No credentials provided",
            headers={"WWW-Authenticate": "Bearer"},
        )
    token = credentials.credentials
    print(f"Received token (first 20 chars): {token[:20]}...")
    try:
        user_id = auth.verify_token(token)
        print(f"Token verified, looking up user_id: {user_id}")
        db_user = crud.get_user_by_id(db, user_id=user_id)
        if not db_user:
            print(f"User not found for user_id: {user_id}")
            raise HTTPException(status_code=401, detail="User not found")
        print(f"User authenticated: {db_user.email}")
        return db_user
    except HTTPException:
        raise
    except Exception as e:
        print(f"Unexpected error in get_current_user: {type(e).__name__}: {str(e)}")
        raise HTTPException(status_code=401, detail=f"Invalid authentication: {str(e)}")

# -------Auth Endpoints -------

@app.post('/auth/register', response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    try:
        db_user = crud.get_user_by_email(db, email= user.email)
        if db_user:
            raise HTTPException(status_code=400, detail="Email already registered")
        return crud.create_user(db , email=user.email, password = user.password)
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

@app.post('/auth/login')
def login(user: schemas.UserCreate, db : Session= Depends(get_db)):
    db_user = crud.get_user_by_email(db, email = user.email)
    if not db_user or not auth.verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail = "Invalid credentials")
    # Convert user_id to string as JWT 'sub' claim must be a string
    token = auth.create_access_token(data={'sub': str(db_user.id)})
    return {"access_token": token, "token_type":"bearer"}


# ------- URL Endpoints -------

@app.post('/urls/', response_model=schemas.UrlOut)
def create_url(
    url: schemas.UrlCreate, 
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    try:
        new_url = crud.create_url(
            db, 
            original_url=url.original_url, 
            user_id=current_user.id, 
            custom_code=url.custom_code
        )
        # Invalidate user's URL cache when new URL is created
        redis_client.invalidate_user_cache(current_user.id)
        return new_url
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get('/urls/{short_code}')
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    """
    Redirect short URL to original URL.
    Returns HTTP 302 redirect response that browsers will automatically follow.
    """
    # Check Redis cache first (fast path)
    cached_url = redis_client.get_cached_url(short_code)
    if cached_url:
        # Increment click in Redis (fast, non-blocking)
        redis_client.increment_click(short_code)
        # Return HTTP 302 redirect - browser will automatically follow
        return RedirectResponse(url=cached_url, status_code=302)
    
    # Cache miss - query database
    db_url = crud.get_url_by_code(db, short_code=short_code)
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    
    # Cache for future requests (1 hour default)
    redis_client.cache_url(short_code, db_url.original_url)
    
    # Increment click in Redis (real-time tracking)
    redis_client.increment_click(short_code)
    
    # Return HTTP 302 redirect - browser will automatically follow
    return RedirectResponse(url=db_url.original_url, status_code=302)

@app.get("/urls", response_model=list[schemas.UrlOut])
def get_user_urls(
    db: Session = Depends(get_db), 
    current_user: models.User = Depends(get_current_user)
):
    # Always query database to get fresh data, then merge with Redis clicks
    # This ensures data consistency and real-time click counts
    urls = crud.get_user_urls(db, user_id=current_user.id)
    
    # Merge Redis click counts with DB data (real-time clicks)
    for url in urls:
        redis_clicks = redis_client.get_click_count(url.short_code)
        if redis_clicks > 0:
            url.clicks = redis_clicks
    
    # Cache the result for faster subsequent requests
    redis_client.cache_user_urls(current_user.id, urls)
    
    return urls

