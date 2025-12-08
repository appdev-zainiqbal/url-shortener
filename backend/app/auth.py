from passlib.context import CryptContext
import bcrypt
from jose import jwt , JWTError
import os
from datetime import datetime, timedelta ,timezone
from fastapi import HTTPException

SECRET_KEY = os.getenv("SECRET_KEY", "supersecret")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 1 day

pwd_context = CryptContext(
    schemes=["bcrypt"], 
    deprecated="auto"
)

def hash_password(password: str):
    # Ensure password is a string
    if not isinstance(password, str):
        password = str(password)
    
    # Bcrypt has a 72 byte limit - ensure password doesn't exceed it
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        # Truncate to 72 bytes, handling UTF-8 boundary properly
        password_bytes = password_bytes[:72]
        # Remove trailing continuation bytes (10xxxxxx) that are incomplete UTF-8 sequences
        while password_bytes and (password_bytes[-1] & 0xC0) == 0x80:
            password_bytes = password_bytes[:-1]    
    # Use bcrypt directly to avoid passlib's length checking issues
    hashed = bcrypt.hashpw(password_bytes, bcrypt.gensalt())
    # Return as string for compatibility with existing code
    return hashed.decode('utf-8')

def verify_password(plain_password:str, hashed_password:str):
    # Use bcrypt directly for verification
    plain_bytes = plain_password.encode('utf-8')
    if len(plain_bytes) > 72:
        plain_bytes = plain_bytes[:72]
    hashed_bytes = hashed_password.encode('utf-8')
    return bcrypt.checkpw(plain_bytes, hashed_bytes)

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    # JWT expects exp as Unix timestamp (integer), not datetime object
    to_encode.update({"exp": int(expire.timestamp())})
    return jwt.encode(to_encode, SECRET_KEY, algorithm = ALGORITHM)


def verify_token(token: str):
    """Verify JWT token and return user ID"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        # JWT 'sub' claim is a string, convert back to integer
        user_id_str = payload.get("sub")
        if user_id_str is None:
            print(f"Token verification failed: No 'sub' claim in payload")
            raise HTTPException(status_code=401, detail="Invalid token: No user ID")
        try:
            user_id = int(user_id_str)
        except (ValueError, TypeError):
            print(f"Token verification failed: Invalid user ID format: {user_id_str}")
            raise HTTPException(status_code=401, detail="Invalid token: Invalid user ID format")
        print(f"Token verified successfully for user_id: {user_id}")
        return user_id
    except JWTError as e:
        print(f"JWT Error: {str(e)}")
        raise HTTPException(status_code=401, detail=f"Invalid token: {str(e)}")
    except HTTPException:
        raise
    except Exception as e:
        print(f"Token verification error: {str(e)}")
        raise HTTPException(status_code=401, detail=f"Token verification failed: {str(e)}")