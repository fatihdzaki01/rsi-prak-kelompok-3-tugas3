from fastapi import APIRouter, Depends

from src.controller.Registration import (
    create_registration,
    delete_registration,
    get_registration,
    get_registrations,
)
from src.dto.Registration import RegistrationResponse
from src.utils.dependencies import get_current_account, require_admin

router = APIRouter(prefix="/registrations", tags=["Registrations"])

# GET — semua user yang sudah login boleh melihat data registrasi
router.get("", response_model=list[RegistrationResponse], dependencies=[Depends(get_current_account)])(get_registrations)
router.get("/{registration_id}", response_model=RegistrationResponse, dependencies=[Depends(get_current_account)])(get_registration)

# POST — semua user yang sudah login boleh mendaftar event
router.post("", response_model=RegistrationResponse, dependencies=[Depends(get_current_account)])(create_registration)

# DELETE — hanya Admin yang boleh menghapus registrasi
router.delete("/{registration_id}", status_code=204, dependencies=[Depends(require_admin)])(delete_registration)
