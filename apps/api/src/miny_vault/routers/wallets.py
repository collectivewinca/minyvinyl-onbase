from fastapi import APIRouter, Depends

from miny_vault.dependencies import require_session, require_wallet_access
from miny_vault.schemas.models import FundRequest, WalletCreate, WalletOut
from miny_vault.services import firestore_ops

router = APIRouter(prefix="/wallets", tags=["wallets"])


@router.post("", response_model=WalletOut)
def create_wallet(payload: WalletCreate, session: dict = Depends(require_session)) -> object:
    return firestore_ops.create_wallet(
        payload.name,
        payload.wallet_type,
        owner_principal_type=session["principal_type"],
        owner_principal_id=session["principal_id"],
    )


@router.post("/{wallet_id}/fund", response_model=WalletOut)
def fund_wallet(wallet_id: str, payload: FundRequest, session: dict = Depends(require_session)) -> object:
    require_wallet_access(wallet_id, session)
    return firestore_ops.fund_wallet(wallet_id, payload.amount)


@router.get("/{wallet_id}", response_model=WalletOut)
def get_wallet(wallet_id: str, session: dict = Depends(require_session)) -> object:
    return require_wallet_access(wallet_id, session)
