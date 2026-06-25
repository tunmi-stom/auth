from fastapi import HTTPException, status
from app.auth.jwt_handler import create_access_token, create_refresh_token, decode_token
from app.schemas.token import Token, TokenPayload

class AuthService:
    @staticmethod
    def register_user(subject: str) -> Token:
        try:
            token = create_refresh_token(subject)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error creating refresh token: {e}"
            )
        return Token(token=token, token_type="refresh")
    
    @staticmethod
    def login_user(subject: str, refresh_token: str) -> Token:
        try:
            access_token = create_access_token(subject)
            try:
                payload = decode_token(refresh_token)
                if payload.get("sub") != subject or payload.get("token_type") != "refresh":
                    raise HTTPException(
                        status_code=status.HTTP_401_UNAUTHORIZED,
                        detail="Invalid refresh token for the given subject."
                    )
            except Exception as e:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Error decoding refresh token: {e}"
                )
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error creating access token: {e}"
            )
        return Token(token=access_token, token_type="access")
    
    @staticmethod
    def retrieve_token_payload(token: str) -> TokenPayload:
        try:
            payload = decode_token(token)
        except Exception as e:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Error decoding token: {e}"
            )
        return TokenPayload(**payload)