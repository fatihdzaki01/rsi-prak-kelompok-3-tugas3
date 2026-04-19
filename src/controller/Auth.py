from fastapi import Depends, HTTPException, status
from sqlmodel import Session

from src.database.connection import get_session
from src.dto.Auth import LoginRequest, RefreshRequest, TokenResponse
from src.services.Auth import AuthService

service = AuthService()


def login(data: LoginRequest, db: Session = Depends(get_session)) -> TokenResponse:
    """Controller untuk endpoint POST /auth/login."""
    try:
        result = service.login(db, data.identifier, data.password)
        return TokenResponse(**result)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )

def refresh(data: RefreshRequest, db: Session = Depends(get_session)) -> dict:
    """Controller untuk endpoint POST /auth/refresh."""
    try:
        result = service.refresh(db, data.refresh_token)
        return result
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"},
        )
