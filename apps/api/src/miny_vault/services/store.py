from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256, sha3_256
from secrets import token_urlsafe
from uuid import uuid4

def now_utc() -> datetime:
    return datetime.now(timezone.utc)


@dataclass
class Store:
    wallets: dict[str, dict] = field(default_factory=dict)
    policies: dict[str, dict] = field(default_factory=dict)
    agents: dict[str, dict] = field(default_factory=dict)
    api_key_to_agent: dict[str, str] = field(default_factory=dict)
    spends: dict[str, dict] = field(default_factory=dict)
    strategies: list[dict] = field(default_factory=list)
    mixtapes: dict[str, dict] = field(default_factory=dict)
    auth_nonces: dict[str, str] = field(default_factory=dict)

    def bootstrap(self) -> None:
        if self.strategies:
            return
        categories = [
            "social_media",
            "playlist_pitching",
            "pr",
            "live_events",
            "merch",
            "advertising",
            "sync_licensing",
            "fan_engagement",
        ]
        for idx in range(1, 26):
            category = categories[(idx - 1) % len(categories)]
            self.strategies.append(
                {
                    "strategy_id": f"strat_{idx:02d}",
                    "title": f"{category.replace('_', ' ').title()} Strategy {idx}",
                    "category": category,
                    "teaser": "Actionable campaign playbook for artist growth.",
                    "details": "Premium details unlocked via agent API key or x402 proof.",
                }
            )

    def create_wallet(self, name: str, wallet_type: str) -> dict:
        wallet_id = f"wal_{uuid4().hex[:10]}"
        wallet = {
            "wallet_id": wallet_id,
            "name": name,
            "wallet_type": wallet_type,
            "fiat_available": Decimal("0"),
            "fiat_reserved": Decimal("0"),
            "onchain_usdc": Decimal("0"),
            "created_at": now_utc(),
        }
        self.wallets[wallet_id] = wallet
        return wallet

    def fund_wallet(self, wallet_id: str, amount: Decimal) -> dict:
        wallet = self.wallets[wallet_id]
        wallet["fiat_available"] += amount
        return wallet

    def register_agent(self, wallet_id: str, name: str) -> dict:
        agent_id = f"agt_{uuid4().hex[:10]}"
        api_key = f"miny_{token_urlsafe(24)}"
        api_hash = sha256(api_key.encode("utf-8")).hexdigest()
        agent = {
            "agent_id": agent_id,
            "wallet_id": wallet_id,
            "name": name,
            "api_key_hash": api_hash,
            "created_at": now_utc(),
        }
        self.agents[agent_id] = agent
        self.api_key_to_agent[api_hash] = agent_id
        return {"agent_id": agent_id, "wallet_id": wallet_id, "name": name, "api_key": api_key}

    def validate_agent_key(self, api_key: str | None) -> str | None:
        if not api_key:
            return None
        api_hash = sha256(api_key.encode("utf-8")).hexdigest()
        return self.api_key_to_agent.get(api_hash)

    def create_spend(self, payload: dict) -> dict:
        spend_id = f"spd_{uuid4().hex[:10]}"
        spend = {
            "spend_id": spend_id,
            "created_at": now_utc(),
            **payload,
        }
        self.spends[spend_id] = spend
        return spend

    def create_mixtape(self, payload: dict) -> dict:
        mixtape_id = f"mix_{uuid4().hex[:10]}"
        mixtape = {
            "mixtape_id": mixtape_id,
            "created_at": now_utc(),
            **payload,
        }
        self.mixtapes[mixtape_id] = mixtape
        return mixtape

    def issue_nonce(self, address: str) -> str:
        nonce = token_urlsafe(16)
        self.auth_nonces[address.lower()] = nonce
        return nonce

    def verify_nonce(self, address: str, nonce: str) -> bool:
        key = address.lower()
        expected = self.auth_nonces.get(key)
        if not expected or expected != nonce:
            return False
        del self.auth_nonces[key]
        return True

    @staticmethod
    def nfc_card_hash(uid: str, secret_salt: str) -> str:
        payload = f"{uid}:{secret_salt}".encode("utf-8")
        return "0x" + sha3_256(payload).hexdigest()

    @staticmethod
    def counterfactual(card_hash: str, chain_id: int = 8453) -> str:
        seed = f"base:{chain_id}:{card_hash}".encode("utf-8")
        digest = sha3_256(seed).hexdigest()
        return "0x" + digest[-40:]


store = Store()
store.bootstrap()
