from fastapi import Header, HTTPException

from miny_vault.services import firestore_ops


def require_session(
    x_miny_session: str | None = Header(default=None),
    authorization: str | None = Header(default=None),
) -> dict:
    token = x_miny_session
    if not token and authorization and authorization.lower().startswith("bearer "):
        token = authorization[7:]

    if not token:
        raise HTTPException(status_code=401, detail="Missing session token")

    session = firestore_ops.get_valid_session(token)
    if not session:
        raise HTTPException(status_code=401, detail="Invalid or expired session")
    return session


def require_wallet_access(wallet_id: str, session: dict) -> dict:
    wallet = firestore_ops.get_wallet(wallet_id)
    if not wallet:
        raise HTTPException(status_code=404, detail="Wallet not found")

    owner_type = wallet.get("owner_principal_type")
    owner_id = wallet.get("owner_principal_id")
    if owner_type != session.get("principal_type") or owner_id != session.get("principal_id"):
        raise HTTPException(status_code=403, detail="Wallet access denied")

    return wallet
