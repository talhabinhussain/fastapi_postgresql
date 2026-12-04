import os
from datetime import datetime, timedelta
from typing import Optional

from dotenv import load_dotenv
from jose import JWTError, jwt

load_dotenv(override=True)

secret_key: str = os.getenv("SECRET_KEY")  # For signing tokens
algorithm: str = "HS256"
access_token_expire_minutes: int = 50


def create_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """Create a signed JWT token."""
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=50))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, secret_key, algorithm=algorithm)


def decode_token(token: str) -> Optional[dict]:
    """Decode and validate a JWT token."""
    try:
        return jwt.decode(token, secret_key, algorithms=[algorithm])
    except JWTError:
        return None


# token = create_token({"email": "talha@gmail.com", "id": 1}, timedelta(seconds=50))

# print(token)


# token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6InRhbGhhQGdtYWlsLmNvbSIsImlkIjoxLCJleHAiOjE3ODMwMjA1ODZ9.TLYEVGkuEEAB0S5-k4KoQWWmHAmCYWn6cWEJEyq36MQ"


# print(decode_token(token))
