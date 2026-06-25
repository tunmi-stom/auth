from fastapi import APIRouter
from app.services.auth_service import AuthService
from app.schemas.token import Token
from app.core.config import settings

router = APIRouter(
    prefix=settings.API_V1_STR,
    tags=["auth"]
)

@router.post("/register", response_model=Token)
async def register_user(subject: str):
    """
    Register a new user and return a refresh token.
    """
    return AuthService.register_user(subject)

@router.post("/login", response_model=Token)
async def login_user(subject: str, refresh_token: str):
    """
    Log in a user and return an access token.
    """
    return AuthService.login_user(subject, refresh_token)

@router.get("/token_payload", response_model=dict)
async def retrieve_payload(token: str):
    """
    Retrieve the payload of a given token.
    """
    return AuthService.retrieve_token_payload(token)