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

