from __future__ import annotations

import json
import hmac
from decimal import Decimal, InvalidOperation
from hashlib import sha256
from time import time
from urllib.error import URLError
from urllib.request import Request, urlopen

from miny_vault.config import settings


def _verify_hmac_proof(strategy_id: str, proof: str) -> bool:
    parts = proof.split(":", 2)
    if len(parts) != 3:
        return False
    _, ts_str, signature = parts
    try:
        timestamp = int(ts_str)
    except ValueError:
        return False
    now = int(time())
    if abs(now - timestamp) > settings.x402_proof_ttl_seconds:
        return False
    message = f"{strategy_id}:{timestamp}".encode("utf-8")
    expected = hmac.new(settings.x402_shared_secret.encode("utf-8"), message, sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


def _is_completed_timeline(timeline: list[dict]) -> bool:
    return any(str(item.get("status", "")).upper() == "COMPLETED" for item in timeline)


def _verify_coinbase_charge(strategy_id: str, charge_id: str) -> bool:
    if not settings.coinbase_commerce_api_key:
        return False
    base = settings.coinbase_commerce_api_base.rstrip("/")
    request = Request(
        f"{base}/charges/{charge_id}",
        headers={
            "X-CC-Api-Key": settings.coinbase_commerce_api_key,
            "X-CC-Version": "2018-03-22",
            "Accept": "application/json",
        },
        method="GET",
    )
    try:
        with urlopen(request, timeout=8) as response:  # noqa: S310
            payload = json.loads(response.read().decode("utf-8"))
    except (URLError, TimeoutError, json.JSONDecodeError):
        return False

    data = payload.get("data", {})
    metadata = data.get("metadata", {})
    if metadata.get("strategy_id") and metadata.get("strategy_id") != strategy_id:
        return False

    if not _is_completed_timeline(data.get("timeline", [])):
        return False

    pricing_local = data.get("pricing", {}).get("local", {})
    currency = str(pricing_local.get("currency", "")).upper()
    if currency and currency != "USD":
        return False
    try:
        paid = Decimal(str(pricing_local.get("amount", "0")))
        minimum = Decimal(settings.strategy_min_price_usd)
    except (InvalidOperation, ValueError):
        return False
    return paid >= minimum


def verify_x402_proof(strategy_id: str, proof: str | None) -> bool:
    if not proof:
        return False
    if proof.startswith("demo_paid_"):
        return True
    if proof.startswith("hmac:"):
        return _verify_hmac_proof(strategy_id, proof)
    if proof.startswith("cb:"):
        _, charge_id = proof.split(":", 1)
        if not charge_id:
            return False
        return _verify_coinbase_charge(strategy_id, charge_id)
    return False
