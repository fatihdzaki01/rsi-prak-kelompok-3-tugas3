from fastapi import APIRouter, Depends

from src.controller.User import (
    create_user,
    delete_user,
    get_user,
    get_users,
    update_user,
)
from src.dto.User import UserResponse
from src.utils.dependencies import require_admin

router = APIRouter(prefix="/users", tags=["Users"])

# Semua endpoint User hanya boleh diakses oleh Admin
router.get("/", response_model=list[UserResponse], dependencies=[Depends(require_admin)])(get_users)
router.get("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_admin)])(get_user)
router.post("/", response_model=UserResponse, dependencies=[Depends(require_admin)])(create_user)
router.put("/{user_id}", response_model=UserResponse, dependencies=[Depends(require_admin)])(update_user)
router.delete("/{user_id}", dependencies=[Depends(require_admin)])(delete_user)
