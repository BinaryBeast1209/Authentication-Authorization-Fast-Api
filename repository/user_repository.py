from sqlalchemy.orm import Session
from models.user import User

def get_user_by_email(db:Session,email:str):
    return db.query(User).filter(User.email==email).first()


def get_user_by_id(db:Session,id:int):
    return db.query(User).filter(User.id==id).first()

def get_all_users(db:Session):
    return db.query(User).all()

def create_user(db:Session,user_data):
    db.add(user_data)
    db.commit()
    db.refresh(user_data)
    return user_data

    
