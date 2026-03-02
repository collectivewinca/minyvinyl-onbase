from __future__ import annotations

import json
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
from secrets import token_urlsafe
from uuid import uuid4

from miny_vault.firebase import get_firestore_client


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _wallets():
    return get_firestore_client().collection("wallets")


def _policies():
    return get_firestore_client().collection("policies")


def _agents():
    return get_firestore_client().collection("agents")


def _spends():
    return get_firestore_client().collection("spends")


def _mixtapes():
    return get_firestore_client().collection("mixtapes")


def _nonces():
    return get_firestore_client().collection("auth_nonces")


def _sessions():
    return get_firestore_client().collection("auth_sessions")


def create_wallet(name: str, wallet_type: str, owner_principal_type: str, owner_principal_id: str) -> dict:
    wallet_id = f"wal_{uuid4().hex[:10]}"
    payload = {
        "wallet_id": wallet_id,
        "name": name,
        "wallet_type": wallet_type,
        "fiat_available": "0",
        "fiat_reserved": "0",
        "onchain_usdc": "0",
        "owner_principal_type": owner_principal_type,
        "owner_principal_id": owner_principal_id,
        "created_at": now_iso(),
    }
    _wallets().document(wallet_id).set(payload)
    return payload


def get_wallet(wallet_id: str) -> dict | None:
    doc = _wallets().document(wallet_id).get()
    if not doc.exists:
        return None
    return doc.to_dict()


def fund_wallet(wallet_id: str, amount: Decimal) -> dict:
    wallet = get_wallet(wallet_id)
    current = Decimal(wallet["fiat_available"])
    wallet["fiat_available"] = str(current + amount)
    _wallets().document(wallet_id).set(wallet)
    return wallet


def save_wallet(wallet: dict) -> None:
    _wallets().document(wallet["wallet_id"]).set(wallet)


def upsert_policy(wallet_id: str, payload: dict) -> dict:
    data = {
        "wallet_id": wallet_id,
        "daily_spend_cap": str(payload["daily_spend_cap"]),
        "per_tx_limit": str(payload["per_tx_limit"]),
        "category_allowlist": payload["category_allowlist"],
        "approval_threshold": str(payload["approval_threshold"]),
    }
    _policies().document(wallet_id).set(data)
    return data


def read_policy(wallet_id: str) -> dict | None:
    doc = _policies().document(wallet_id).get()
    if not doc.exists:
        return None
    data = doc.to_dict()
    return {
        "wallet_id": wallet_id,
        "daily_spend_cap": Decimal(data["daily_spend_cap"]),
        "per_tx_limit": Decimal(data["per_tx_limit"]),
        "category_allowlist": data["category_allowlist"],
        "approval_threshold": Decimal(data["approval_threshold"]),
    }


def create_agent(wallet_id: str, name: str) -> dict:
    agent_id = f"agt_{uuid4().hex[:10]}"
    api_key = f"miny_{token_urlsafe(24)}"
    api_hash = sha256(api_key.encode("utf-8")).hexdigest()
    data = {
        "agent_id": agent_id,
        "wallet_id": wallet_id,
        "name": name,
        "api_key_hash": api_hash,
        "created_at": now_iso(),
    }
    _agents().document(agent_id).set(data)
    return {"agent_id": agent_id, "wallet_id": wallet_id, "name": name, "api_key": api_key}


def get_agent(agent_id: str) -> dict | None:
    doc = _agents().document(agent_id).get()
    if not doc.exists:
        return None
    return doc.to_dict()


def rotate_agent_key(agent_id: str) -> dict | None:
    agent = get_agent(agent_id)
    if not agent:
        return None
    api_key = f"miny_{token_urlsafe(24)}"
    api_hash = sha256(api_key.encode("utf-8")).hexdigest()
    agent["api_key_hash"] = api_hash
    agent["rotated_at"] = now_iso()
    _agents().document(agent_id).set(agent)
    return {
        "agent_id": agent["agent_id"],
        "wallet_id": agent["wallet_id"],
        "name": agent["name"],
        "api_key": api_key,
        "rotated_at": agent["rotated_at"],
    }


def validate_agent_key(api_key: str | None) -> dict | None:
    if not api_key:
        return None
    api_hash = sha256(api_key.encode("utf-8")).hexdigest()
    matches = _agents().where("api_key_hash", "==", api_hash).limit(1).stream()
    for row in matches:
        return row.to_dict()
    return None


def create_spend(payload: dict) -> dict:
    spend_id = f"spd_{uuid4().hex[:10]}"
    data = {
        "spend_id": spend_id,
        "created_at": now_iso(),
        "wallet_id": payload["wallet_id"],
        "category": payload["category"],
        "merchant": payload["merchant"],
        "amount": str(payload["amount"]),
        "status": payload["status"],
        "note": payload.get("note"),
    }
    _spends().document(spend_id).set(data)
    return data


def get_spend(spend_id: str) -> dict | None:
    doc = _spends().document(spend_id).get()
    if not doc.exists:
        return None
    return doc.to_dict()


def update_spend(spend_id: str, patch: dict) -> dict:
    spend = get_spend(spend_id)
    spend.update(patch)
    _spends().document(spend_id).set(spend)
    return spend


def list_spends() -> list[dict]:
    rows = [d.to_dict() for d in _spends().stream()]
    return sorted(rows, key=lambda x: x["created_at"], reverse=True)


def list_wallet_ids_for_owner(principal_type: str, principal_id: str) -> set[str]:
    rows = (
        _wallets()
        .where("owner_principal_type", "==", principal_type)
        .where("owner_principal_id", "==", principal_id)
        .stream()
    )
    return {d.to_dict()["wallet_id"] for d in rows}


def list_spends_for_owner(principal_type: str, principal_id: str) -> list[dict]:
    wallet_ids = list_wallet_ids_for_owner(principal_type, principal_id)
    if not wallet_ids:
        return []
    rows = [d.to_dict() for d in _spends().stream()]
    scoped = [row for row in rows if row.get("wallet_id") in wallet_ids]
    return sorted(scoped, key=lambda x: x["created_at"], reverse=True)


def wallet_day_total(wallet_id: str, statuses: set[str]) -> Decimal:
    rows = [d.to_dict() for d in _spends().where("wallet_id", "==", wallet_id).stream()]
    today = datetime.now(timezone.utc).date()
    total = Decimal("0")
    for row in rows:
        created_at = datetime.fromisoformat(row["created_at"])
        if created_at.date() == today and row["status"] in statuses:
            total += Decimal(row["amount"])
    return total


def create_mixtape(payload: dict) -> dict:
    mixtape_id = f"mix_{uuid4().hex[:10]}"
    data = {
        "mixtape_id": mixtape_id,
        "title": payload["title"],
        "curator": payload["curator"],
        "cover_image_url": payload.get("cover_image_url"),
        "tracks": payload["tracks"],
        "created_at": now_iso(),
    }
    _mixtapes().document(mixtape_id).set(data)
    return data


def list_mixtapes() -> list[dict]:
    rows = [d.to_dict() for d in _mixtapes().stream()]
    return sorted(rows, key=lambda x: x["created_at"], reverse=True)


def issue_nonce(address: str, message: str, nonce: str | None = None) -> str:
    value = nonce or token_urlsafe(16)
    _nonces().document(address.lower()).set(
        {"address": address.lower(), "nonce": value, "message": message, "created_at": now_iso()}
    )
    return value


def consume_nonce(address: str, nonce: str) -> dict | None:
    ref = _nonces().document(address.lower())
    doc = ref.get()
    if not doc.exists:
        return None
    data = doc.to_dict()
    if data["nonce"] != nonce:
        return None
    ref.delete()
    return data


def ping_firestore() -> bool:
    try:
        client = get_firestore_client()
        next(client.collections(), None)
        return True
    except Exception:
        return False


def create_session(token: str, principal_type: str, principal_id: str, ttl_hours: int = 24) -> dict:
    created = datetime.now(timezone.utc)
    expires = created.timestamp() + (ttl_hours * 3600)
    payload = {
        "token": token,
        "principal_type": principal_type,
        "principal_id": principal_id,
        "created_at": created.isoformat(),
        "expires_at": datetime.fromtimestamp(expires, tz=timezone.utc).isoformat(),
    }
    _sessions().document(token).set(payload)
    return payload


def get_valid_session(token: str | None) -> dict | None:
    if not token:
        return None
    doc = _sessions().document(token).get()
    if not doc.exists:
        return None
    data = doc.to_dict()
    expires = datetime.fromisoformat(data["expires_at"])
    now = datetime.now(timezone.utc)
    if expires < now:
        _sessions().document(token).delete()
        return None
    return data
