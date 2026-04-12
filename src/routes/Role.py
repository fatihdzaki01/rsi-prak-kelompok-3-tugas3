from fastapi import APIRouter, Depends

from src.controller.Role import (
    create_role,
    delete_role,
    get_role,
    get_roles,
    update_role,
)
from src.utils.dependencies import require_admin

router = APIRouter(prefix="/roles", tags=["Roles"])

# Semua endpoint Role hanya boleh diakses oleh Admin
router.get("/", dependencies=[Depends(require_admin)])(get_roles)
router.get("/{role_id}", dependencies=[Depends(require_admin)])(get_role)
router.post("/", dependencies=[Depends(require_admin)])(create_role)
router.put("/{role_id}", dependencies=[Depends(require_admin)])(update_role)
router.delete("/{role_id}", dependencies=[Depends(require_admin)])(delete_role)
