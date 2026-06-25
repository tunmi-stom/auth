from datetime import datetime, timedelta
from typing import Optional, Any, List, Dict
from jose import jwt
from app.core.config import settings


def create_access_token(
    subject: str, expires_delta: Optional[timedelta] = None
) -> str:
    """Create JWT Access Token

    Args:
        subject (str): subject of the token
        expires_delta (Optional[timedelta], optional): Expiry of the token. Defaults to None.

    Returns:
        str: An access token that is shortlived.
    """
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode = {
        "sub": str(subject),
        "exp": expire,
        "iat": datetime.utcnow(),
        "token_type": "access",
    }
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt


def decode_token(token: str) -> Dict[str, Any]:
    """Decodes a JWT

    Args:
        token (str): The JWT token to decode

    Returns:
        Dict[str, Any]: The decoded token payload
    """
    payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    return payload


def create_refresh_token(subject: str) -> str:
    """Create Refresh Token

    Args:
        subject (str): subject of the token

    Returns:
        str: A refresh token that is longer-lived.
    """
    expire = datetime.utcnow() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    to_encode = {
        "sub": str(subject),
        "exp": expire,
        "iat": datetime.utcnow(),
        "token_type": "refresh",
    }
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, settings.ALGORITHM)
    return encoded_jwt
