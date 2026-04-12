from fastapi import APIRouter, Depends

from src.controller.Account import (
    create_account,
    delete_account,
    get_account,
    get_accounts,
    update_account,
)
from src.utils.dependencies import require_admin

router = APIRouter(prefix="/accounts", tags=["Accounts"])

# Semua endpoint Account hanya boleh diakses oleh Admin
router.get("/", dependencies=[Depends(require_admin)])(get_accounts)
router.get("/{account_id}", dependencies=[Depends(require_admin)])(get_account)
router.post("/", dependencies=[Depends(require_admin)])(create_account)
router.put("/{account_id}", dependencies=[Depends(require_admin)])(update_account)
router.delete("/{account_id}", dependencies=[Depends(require_admin)])(delete_account)
