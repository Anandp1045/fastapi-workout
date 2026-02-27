from pydantic import BaseModel
from app.models import User
from fastapi import APIRouter, Depends, HTTPException
from app.db_connection import get_db
from sqlalchemy.orm import Session, load_only
from pwdlib import PasswordHash
from datetime import datetime
from typing import Optional


password_hash = PasswordHash.recommended()

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def get_password_hash(password):
    return password_hash.hash(password)

class UserCreateModel(BaseModel):
    
    name: str
    email: str
    password: str
    confirm_password: str

class UserResponseModel(BaseModel):
    
    id: int
    name: str
    email: str
    created_at: datetime
    is_active: bool
    
router = APIRouter(prefix='/users', tags=['users'])

@router.post('/', response_model=UserResponseModel)
async def create_user(user: UserCreateModel, db: Session=Depends(get_db)):
    
    print("It comes here")
    email_exists_obj = db.query(User).filter(User.email==user.email).first()
    if email_exists_obj:
        raise HTTPException(detail=f"user with this email {user.email} already exists", status_code=400)
    print("1")
    if user.password != user.confirm_password:
        raise HTTPException(status_code=400, detail="password mismatched")
    print("2")
    hashed_password = get_password_hash(user.password)
    print("3")
    user_obj = User(name=user.name, email=user.email, hashed_password=hashed_password)
    db.add(user_obj)
    db.commit()
    db.refresh(user_obj)
    
    return user_obj

@router.get('/', response_model=list[UserResponseModel])
async def get_users_list(db: Session = Depends(get_db)):
    user_obj = db.query(User).order_by(User.id.asc()).all()
    return user_obj

@router.get('/{user_id}/', response_model=UserResponseModel)
async def get_user(user_id: int, db: Session=Depends(get_db)):
    
    user_obj = db.query(User).options(load_only(User.id, User.email, User.name, User.created_at, User.is_active)).filter(User.id==user_id).first()
    if not user_obj:
        raise HTTPException (status_code=404, detail='user is not found')
    return user_obj