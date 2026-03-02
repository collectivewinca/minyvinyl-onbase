from fastapi import APIRouter, Depends, HTTPException

from miny_vault.dependencies import require_session, require_wallet_access
from miny_vault.schemas.models import AgentCreate, AgentOut, AgentRotateOut
from miny_vault.services import firestore_ops

router = APIRouter(prefix="/agents", tags=["agents"])


@router.post("", response_model=AgentOut)
def register_agent(payload: AgentCreate, session: dict = Depends(require_session)) -> dict:
    require_wallet_access(payload.wallet_id, session)
    return firestore_ops.create_agent(payload.wallet_id, payload.name)


@router.post("/{agent_id}/rotate-key", response_model=AgentRotateOut)
def rotate_agent_key(agent_id: str, session: dict = Depends(require_session)) -> dict:
    agent = firestore_ops.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    require_wallet_access(agent["wallet_id"], session)
    rotated = firestore_ops.rotate_agent_key(agent_id)
    if not rotated:
        raise HTTPException(status_code=404, detail="Agent not found")
    return rotated
