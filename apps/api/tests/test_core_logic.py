import hmac
from decimal import Decimal
from hashlib import sha256

from miny_vault.config import settings
from miny_vault.services.policy import evaluate_policy
from miny_vault.services.store import Store
from miny_vault.services import x402


def test_policy_evaluate_approved():
    policy = {
        "daily_spend_cap": Decimal("500"),
        "per_tx_limit": Decimal("200"),
        "category_allowlist": ["marketing"],
        "approval_threshold": Decimal("100"),
    }
    spend = {
        "amount": Decimal("50"),
        "category": "marketing",
    }
    status = evaluate_policy(policy, spend, Decimal("0"))
    assert status == "approved"


def test_nfc_and_counterfactual_derivation():
    card_hash = Store.nfc_card_hash("ABC123", "secret")
    address = Store.counterfactual(card_hash)
    assert card_hash.startswith("0x")
    assert len(card_hash) == 66
    assert address.startswith("0x")
    assert len(address) == 42


def test_x402_hmac_proof_verification(monkeypatch):
    fixed_now = 1_700_000_000
    monkeypatch.setattr(x402, "time", lambda: fixed_now)
    timestamp = fixed_now
    strategy_id = "strat_01"
    message = f"{strategy_id}:{timestamp}".encode("utf-8")
    signature = hmac.new(settings.x402_shared_secret.encode("utf-8"), message, sha256).hexdigest()
    proof = f"hmac:{timestamp}:{signature}"
    assert x402.verify_x402_proof(strategy_id, proof)


def test_x402_hmac_proof_expired(monkeypatch):
    fixed_now = 1_700_000_000
    monkeypatch.setattr(x402, "time", lambda: fixed_now)
    stale_timestamp = fixed_now - (settings.x402_proof_ttl_seconds + 5)
    strategy_id = "strat_01"
    message = f"{strategy_id}:{stale_timestamp}".encode("utf-8")
    signature = hmac.new(settings.x402_shared_secret.encode("utf-8"), message, sha256).hexdigest()
    proof = f"hmac:{stale_timestamp}:{signature}"
    assert not x402.verify_x402_proof(strategy_id, proof)
