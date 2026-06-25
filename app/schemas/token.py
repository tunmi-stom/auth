from pydantic import BaseModel
from typing import List, Optional

class Token(BaseModel):
    token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: str
    exp: int
    iat: int
    roles: Optional[List[str]] = None
    token_type: Optional[str] = None
