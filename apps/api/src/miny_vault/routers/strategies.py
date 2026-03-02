from fastapi import APIRouter, Header, HTTPException

from miny_vault.schemas.models import StrategyDetailOut, StrategyOut
from miny_vault.services import firestore_ops
from miny_vault.services.store import store
from miny_vault.services.x402 import verify_x402_proof

router = APIRouter(prefix="/strategies", tags=["strategies"])


@router.get("", response_model=list[StrategyOut])
def list_strategies() -> list[dict]:
    return [
        {
            "strategy_id": s["strategy_id"],
            "title": s["title"],
            "category": s["category"],
            "teaser": s["teaser"],
        }
        for s in store.strategies
    ]


@router.get("/{strategy_id}", response_model=StrategyDetailOut)
def strategy_detail(
    strategy_id: str,
    x_agent_api_key: str | None = Header(default=None),
    x_x402_proof: str | None = Header(default=None),
) -> dict:
    strategy = next((s for s in store.strategies if s["strategy_id"] == strategy_id), None)
    if not strategy:
        raise HTTPException(status_code=404, detail="Strategy not found")
    has_agent_key = bool(firestore_ops.validate_agent_key(x_agent_api_key))
    has_x402 = verify_x402_proof(strategy_id, x_x402_proof)
    if not has_agent_key and not has_x402:
        raise HTTPException(status_code=402, detail="Payment or valid agent key required")
    return strategy
