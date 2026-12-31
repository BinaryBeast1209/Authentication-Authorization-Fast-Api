from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from dependencies.auth import admin_only
from repository.user_repository import get_all_users
from schemas.user_schema import UserResponse

router=APIRouter(prefix="/users",tags=["Users"])

@router.get("/",response_model=list[UserResponse])
def get_users(db:Session=Depends(get_db),admin=Depends(admin_only)):
    return get_all_users(db)