from fastapi import APIRouter, Depends

from src.controller.Event import (
    create_event,
    delete_event,
    get_event,
    get_events,
    update_event,
)
from src.utils.dependencies import get_current_account, require_admin

router = APIRouter(prefix="/events", tags=["Events"])

# GET — semua user yang sudah login (admin dan user biasa) boleh mengakses
router.get("/", dependencies=[Depends(get_current_account)])(get_events)
router.get("/{event_id}", dependencies=[Depends(get_current_account)])(get_event)

# POST, PUT, DELETE — hanya Admin yang diizinkan
router.post("/", dependencies=[Depends(require_admin)])(create_event)
router.put("/{event_id}", dependencies=[Depends(require_admin)])(update_event)
router.delete("/{event_id}", dependencies=[Depends(require_admin)])(delete_event)
