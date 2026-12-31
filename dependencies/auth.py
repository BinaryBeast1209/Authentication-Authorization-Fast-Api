from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from database import get_db
from repository.user_repository import get_user_by_id
from core.security import decode_access_token

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    try:
        payload=decode_access_token(token)
        user_id=int(payload["sub"])
    except Exception:
        raise HTTPException(status_code=401,detail="Invalid or Expsired Token",headers={"WWW-Authenticate":"Bearer"})
    user=get_user_by_id(db,user_id)
    if not user:
        raise HTTPException(status_code=401,detail="User Not Found")
    return user

def admin_only(current_user=Depends(get_current_user)):
    if current_user.role!="admin":
        raise HTTPException(status_code=403,detail="Admin Access required")
    return current_user
