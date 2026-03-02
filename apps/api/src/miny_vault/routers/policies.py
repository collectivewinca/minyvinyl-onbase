from fastapi import APIRouter, Depends, HTTPException

from miny_vault.dependencies import require_session, require_wallet_access
from miny_vault.schemas.models import PolicyIn
from miny_vault.services import firestore_ops

router = APIRouter(prefix="/policies", tags=["policies"])


@router.put("/{wallet_id}")
def upsert_policy(wallet_id: str, payload: PolicyIn, session: dict = Depends(require_session)) -> dict:
    require_wallet_access(wallet_id, session)
    data = payload.model_dump()
    return firestore_ops.upsert_policy(wallet_id, data)


@router.get("/{wallet_id}")
def get_policy(wallet_id: str, session: dict = Depends(require_session)) -> dict:
    require_wallet_access(wallet_id, session)
    policy = firestore_ops.read_policy(wallet_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy
