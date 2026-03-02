from decimal import Decimal

from fastapi import APIRouter, Depends, Header, HTTPException

from miny_vault.dependencies import require_session, require_wallet_access
from miny_vault.schemas.models import SpendCreate, SpendOut
from miny_vault.services import firestore_ops
from miny_vault.services.policy import evaluate_policy

router = APIRouter(prefix="/spending", tags=["spending"])


@router.post("/propose", response_model=SpendOut)
def propose_spend(
    payload: SpendCreate,
    x_agent_api_key: str | None = Header(default=None),
    session: dict = Depends(require_session),
) -> object:
    require_wallet_access(payload.wallet_id, session)
    agent = firestore_ops.validate_agent_key(x_agent_api_key)
    if not agent:
        raise HTTPException(status_code=401, detail="Valid agent API key required")
    if agent.get("wallet_id") != payload.wallet_id:
        raise HTTPException(status_code=403, detail="Agent is not scoped to this wallet")

    policy = firestore_ops.read_policy(payload.wallet_id)
    if not policy:
        raise HTTPException(status_code=400, detail="Policy must be set before spending")

    todays_total = firestore_ops.wallet_day_total(payload.wallet_id, {"approved", "executed", "needs_approval"})

    spend_data = payload.model_dump()
    status = evaluate_policy(policy, spend_data, todays_total)
    spend = firestore_ops.create_spend({**spend_data, "status": status})
    return spend


@router.post("/{spend_id}/approve", response_model=SpendOut)
def approve_spend(spend_id: str, session: dict = Depends(require_session)) -> object:
    spend = firestore_ops.get_spend(spend_id)
    if not spend:
        raise HTTPException(status_code=404, detail="Spend request not found")
    require_wallet_access(spend["wallet_id"], session)
    if spend["status"] != "needs_approval":
        raise HTTPException(status_code=400, detail="Spend is not pending approval")
    return firestore_ops.update_spend(spend_id, {"status": "approved"})


@router.post("/{spend_id}/execute", response_model=SpendOut)
def execute_spend(spend_id: str, session: dict = Depends(require_session)) -> object:
    spend = firestore_ops.get_spend(spend_id)
    if not spend:
        raise HTTPException(status_code=404, detail="Spend request not found")
    require_wallet_access(spend["wallet_id"], session)
    if spend["status"] not in {"approved"}:
        raise HTTPException(status_code=400, detail="Spend must be approved before execution")
    wallet = firestore_ops.get_wallet(spend["wallet_id"])
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")
    if Decimal(wallet["fiat_available"]) < Decimal(spend["amount"]):
        raise HTTPException(status_code=400, detail="Insufficient wallet balance")
    wallet["fiat_available"] = str(Decimal(wallet["fiat_available"]) - Decimal(spend["amount"]))
    firestore_ops.save_wallet(wallet)
    return firestore_ops.update_spend(spend_id, {"status": "executed"})


@router.get("", response_model=list[SpendOut])
def list_spending(session: dict = Depends(require_session)) -> list[object]:
    return firestore_ops.list_spends_for_owner(session["principal_type"], session["principal_id"])
