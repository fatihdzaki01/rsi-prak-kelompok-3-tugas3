from pydantic import BaseModel


class LoginRequest(BaseModel):
    identifier: str  # bisa username atau email
    password: str


class RefreshRequest(BaseModel):
    refresh_token: str


class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str          # ← tambahan baru
    token_type: str = "bearer"
