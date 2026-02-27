from pydantic import BaseModel
from app.models import User
from fastapi import APIRouter, Depends, HTTPException, Form
from app.db_connection import get_db
from sqlalchemy.orm import session

from api.users import verify_password
from app.utils import create_access_token, TokenResponse

class loginModel(BaseModel):
    username: str
    password: str


router = APIRouter(prefix='/auth', tags=['auth'])

@router.post('/login', response_model=TokenResponse)
async def login(username: str = Form(...), password: str = Form(...), db: session=Depends(get_db)):
    
    user_obj = db.query(User).filter(User.email==username).first()
    if not user_obj or  verify_password(password, user_obj.hashed_password):
        raise HTTPException(detail="Invalid email or password", status_code=401)
    
    data = {
        'user_id': user_obj.id,
        'email': user_obj.email,
        'name': user_obj.name
    }
    
    token_data = create_access_token(data=data)
    
    token_res = {
        'access_token': token_data
    }
    return token_res