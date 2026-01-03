from jose import jwt
from passlib.context import CryptContext

SECRET = "secret123"
pwd = CryptContext(schemes=["bcrypt"])

def hash_password(p):
    return pwd.hash(p)

def verify(p, h):
    return pwd.verify(p, h)

def create_token(email):
    return jwt.encode({"sub": email}, SECRET, algorithm="HS256")
