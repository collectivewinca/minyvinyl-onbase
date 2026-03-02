from fastapi import APIRouter

from miny_vault.config import settings
from miny_vault.schemas.models import NfcHashOut, NfcHashRequest
from miny_vault.services.store import store

router = APIRouter(prefix="/nfc", tags=["nfc"])


@router.post("/card-hash", response_model=NfcHashOut)
def derive_card_hash(payload: NfcHashRequest) -> dict:
    return {
        "uid": payload.uid,
        "card_hash": store.nfc_card_hash(payload.uid, settings.nfc_secret_salt),
    }
