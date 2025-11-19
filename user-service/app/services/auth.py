from passlib.context import CryptContext
from jose import jwt
import os
from datetime import datetime, timedelta

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")


def hash_password(password: str) -> str:
    # bcrypt has a 72-byte limit; truncate if necessary
    password_bytes = password.encode('utf-8')
    if len(password_bytes) > 72:
        password = password_bytes[:72].decode('utf-8', errors='ignore')
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    # bcrypt has a 72-byte limit; truncate if necessary
    plain_bytes = plain.encode('utf-8')
    if len(plain_bytes) > 72:
        plain = plain_bytes[:72].decode('utf-8', errors='ignore')
    return pwd_context.verify(plain, hashed)


def create_access_token(subject: str, expires_hours: int = 24) -> tuple[str, int]:
    now = datetime.utcnow()
    exp = now + timedelta(hours=expires_hours)
    payload = {"sub": subject, "iat": int(now.timestamp()), "exp": int(exp.timestamp())}
    token = jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token, int(exp.timestamp() - int(now.timestamp()))


def decode_token(token: str) -> dict:
    return jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
