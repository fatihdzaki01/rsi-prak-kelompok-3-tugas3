from fastapi import APIRouter

from src.controller.Auth import login, refresh
from src.dto.Auth import TokenResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

router.post("/login", response_model=TokenResponse)(login)
router.post("/refresh")(refresh)
