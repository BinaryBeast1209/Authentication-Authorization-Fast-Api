from repository.user_repository import (get_user_by_email,create_user)
from models.user import User
from core.security import (hash_password,verify_password,create_access_token)
def register_user(db,user_data):
    existing_user=get_user_by_email(db,user_data.email)
    if existing_user:
        raise ValueError("Email Already Exists")
    hashed_password=hash_password(user_data.password)
    new_user=User(name=user_data.name,email=user_data.email,password=hashed_password,role="user")
    return create_user(db,new_user)

def login_user(db,user_data):
    user=get_user_by_email(db,user_data.email)
    if not user:
        raise ValueError("Invalid Email or Password")
    if not verify_password(user_data.password,user.password):
        raise ValueError("Invalid Email or Password")
    token=create_access_token(user.id,user.role)
    return token
    
