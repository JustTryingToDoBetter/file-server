'''
Password hashing
jwt encoding and decoding
auth dependices

'''

import os
import re
from datetime import datetime, timedelta
from jose import JWTError, jwt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from sqlalchemy.orm import Session
from app import models, database
from dotenv import load_dotenv
from uuid import uuid4



load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY","change-me")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
_SAFE_FILENAME_CHARS = re.compile(r'[^A-Za-z0-9_.-]')

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

#Password hashing functions

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

#JWT functions

def create_access_token(data:dict, expires_delta: timedelta = None) -> str:
    to_encode = data.copy()
    expire = datetime.now() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire, "sub": data.get("sub")})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
    

## db dependencies

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

## cur user dependency
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(models.User).filter(models.User.username == username).first()
    if user is None:
        raise credentials_exception
    return user

def sanitize_filename(filename: str) -> str:
    """
    Sanitize the filename to ensure it only contains safe characters.
    """
    ## take away any path components
    name = filename.split("/")[-1].split('\\')[-1]

    ## replace unsafe characters with underscore
    name = _SAFE_FILENAME_CHARS.sub('_', name)
    ##prefix with random uuid to avoid collisions
    return f"{uuid4().hex}_{name}"