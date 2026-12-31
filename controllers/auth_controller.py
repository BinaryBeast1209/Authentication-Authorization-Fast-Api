from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.user_schema import(
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse
)
from services.auth_service import (register_user,login_user)
from dependencies.auth import get_current_user

router=APIRouter(prefix="/auth",tags=["Authentication"])

@router.post("/register",response_model=UserResponse)
def register(user_data:UserCreate,db:Session=Depends(get_db)):
    try:
        return register_user(db,user_data)
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))


@router.post("/login",response_model=TokenResponse)
def login(user_data:UserLogin,db:Session=Depends(get_db)):
    try:
        token=login_user(db,user_data)
        return{
            "access_token":token,
            "token_type":"bearer"
        }
    except ValueError as e:
        raise HTTPException(status_code=400,detail=str(e))



@router.get("/me",response_model=UserResponse)
def my_profile(current_user=Depends(get_current_user)):
    return current_user