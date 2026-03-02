from fastapi import APIRouter

from miny_vault.schemas.models import CounterfactualOut, CounterfactualRequest
from miny_vault.services.store import store

router = APIRouter(prefix="/onchain", tags=["onchain"])


@router.post("/counterfactual", response_model=CounterfactualOut)
def derive_counterfactual(payload: CounterfactualRequest) -> dict:
    return {
        "card_hash": payload.card_hash,
        "chain_id": 8453,
        "predicted_account": store.counterfactual(payload.card_hash),
    }
