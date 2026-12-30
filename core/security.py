from pwdlib import PasswordHash
import jwt
from datetime import datetime,timedelta,timezone
SECRET_KEY="supersecretkey10183939#%#&*(*)"
ALGORITHM="HS256"
password_hash=PasswordHash.recommended()

def hash_password(password:str):
    return password_hash.hash(password)

def verify_password(plain_password,hashed_password):
    return password_hash.verify(plain_password,hashed_password)

def create_access_token(user_id:int,role:str):
    payload={
        "sub": str(user_id),
        "role": role,
        "exp":datetime.now(timezone.utc) + timedelta(minutes=30)
    }
    token=jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)
    return token
def decode_access_token(token:str):
    return jwt.decode(token,SECRET_KEY,algorithm=ALGORITHM)

