## register/lgin routes

'''
hadnles :
- user registrattion 
- user login
- middleware to protetc routes
- token generation and validation
- password hashing
'''
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app import models, schemas, utils
from app.database import SessionLocal

# register auth router
auth_router = APIRouter()
@auth_router.post("/register")
def register(user_in: schemas.UserCreate, db: Session = Depends(utils.get_db)):
    '''
    handles user registration
    '''
    # check if user already exists
    # using username or email

    existing = db.query(models.User).filter(
        (models.User.username == user_in.username) | (models.User.email == user_in.email)
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Username or email already exists")
    
    # hash the password

    hashed = utils.get_password_hash(user_in.password)
    # create the user
    user = models.User(
        username=user_in.username,
        email=user_in.email,
        hashed_password=hashed
    )
    # add to db
    db.add(user)
    db.commit()
    db.refresh(user)
    access_token = utils.create_access_token({"sub": user.username})
    print("debug: checking token:", access_token)
    return {"access_token": access_token, "token_type": "bearer"}

#login route
@auth_router.post("/login", response_model=schemas.Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(utils.get_db)):
    '''
    handles user login
    '''
    # check if user exists and verify password
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    # if user does not exist or password is incorrect, raise exception
    if not user or not utils.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # create access token
    access_token = utils.create_access_token({"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}



