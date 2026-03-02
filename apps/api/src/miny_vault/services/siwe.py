from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

from miny_vault.config import settings

try:
    from eth_account.messages import encode_defunct
    from eth_account import Account

    HAS_ETH_ACCOUNT = True
except ImportError:  # pragma: no cover - optional runtime dependency
    HAS_ETH_ACCOUNT = False


@dataclass
class VerifyResult:
    ok: bool
    reason: str = ""


def build_signin_message(address: str, nonce: str) -> str:
    issued_at = datetime.now(timezone.utc).isoformat()
    return (
        f"{settings.siwe_domain} wants you to sign in with your Ethereum account:\n"
        f"{address.lower()}\n\n"
        "Sign in to MINY Agent Vault.\n\n"
        f"URI: {settings.siwe_uri}\n"
        "Version: 1\n"
        f"Chain ID: {settings.siwe_chain_id}\n"
        f"Nonce: {nonce}\n"
        f"Issued At: {issued_at}"
    )


def verify_signature(address: str, message: str, signature: str) -> VerifyResult:
    if not HAS_ETH_ACCOUNT:
        return VerifyResult(ok=False, reason="eth-account not installed")
    try:
        encoded = encode_defunct(text=message)
        recovered = Account.recover_message(encoded, signature=signature)
        if recovered.lower() != address.lower():
            return VerifyResult(ok=False, reason="signature mismatch")
        return VerifyResult(ok=True)
    except Exception as exc:  # pragma: no cover - wallet formatting differences
        return VerifyResult(ok=False, reason=str(exc))
