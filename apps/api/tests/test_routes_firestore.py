from types import SimpleNamespace

from fastapi.testclient import TestClient

from miny_vault.main import app
from miny_vault.routers import auth as auth_router
from miny_vault.services import firestore_ops


class FakeStore:
    def __init__(self):
        self.wallets = {}
        self.policies = {}
        self.agents = {}
        self.spends = {}
        self.mixtapes = {}
        self.nonces = {}
        self.sessions = {}

    def create_wallet(self, name, wallet_type, owner_principal_type, owner_principal_id):
        wallet = {
            "wallet_id": "wal_test",
            "name": name,
            "wallet_type": wallet_type,
            "fiat_available": "0",
            "fiat_reserved": "0",
            "onchain_usdc": "0",
            "owner_principal_type": owner_principal_type,
            "owner_principal_id": owner_principal_id,
            "created_at": "2026-01-01T00:00:00+00:00",
        }
        self.wallets[wallet["wallet_id"]] = wallet
        return wallet

    def get_wallet(self, wallet_id):
        return self.wallets.get(wallet_id)

    def fund_wallet(self, wallet_id, amount):
        wallet = self.wallets[wallet_id]
        wallet["fiat_available"] = str(float(wallet["fiat_available"]) + float(amount))
        return wallet

    def save_wallet(self, wallet):
        self.wallets[wallet["wallet_id"]] = wallet

    def upsert_policy(self, wallet_id, payload):
        data = {
            "wallet_id": wallet_id,
            "daily_spend_cap": str(payload["daily_spend_cap"]),
            "per_tx_limit": str(payload["per_tx_limit"]),
            "category_allowlist": payload["category_allowlist"],
            "approval_threshold": str(payload["approval_threshold"]),
        }
        self.policies[wallet_id] = data
        return data

    def read_policy(self, wallet_id):
        policy = self.policies.get(wallet_id)
        if not policy:
            return None
        return {
            "wallet_id": wallet_id,
            "daily_spend_cap": float(policy["daily_spend_cap"]),
            "per_tx_limit": float(policy["per_tx_limit"]),
            "category_allowlist": policy["category_allowlist"],
            "approval_threshold": float(policy["approval_threshold"]),
        }

    def create_agent(self, wallet_id, name):
        agent = {"agent_id": "agt_test", "wallet_id": wallet_id, "name": name, "api_key": "miny_test_key"}
        self.agents[agent["agent_id"]] = {**agent, "api_key_hash": "x"}
        return agent

    def rotate_agent_key(self, agent_id):
        agent = self.agents.get(agent_id)
        if not agent:
            return None
        return {
            "agent_id": agent_id,
            "wallet_id": agent["wallet_id"],
            "name": agent["name"],
            "api_key": "miny_rotated_key",
            "rotated_at": "2026-01-01T00:00:00+00:00",
        }

    def get_agent(self, agent_id):
        return self.agents.get(agent_id)

    def validate_agent_key(self, api_key):
        return {"agent_id": "agt_test", "wallet_id": "wal_test"} if api_key == "miny_test_key" else None

    def create_spend(self, payload):
        spend = {
            "spend_id": "spd_test",
            "created_at": "2026-01-01T00:00:00+00:00",
            "wallet_id": payload["wallet_id"],
            "category": payload["category"],
            "merchant": payload["merchant"],
            "amount": str(payload["amount"]),
            "status": payload["status"],
            "note": payload.get("note"),
        }
        self.spends[spend["spend_id"]] = spend
        return spend

    def wallet_day_total(self, wallet_id, statuses):
        total = 0.0
        for spend in self.spends.values():
            if spend["wallet_id"] == wallet_id and spend["status"] in statuses:
                total += float(spend["amount"])
        from decimal import Decimal

        return Decimal(str(total))

    def get_spend(self, spend_id):
        return self.spends.get(spend_id)

    def update_spend(self, spend_id, patch):
        self.spends[spend_id].update(patch)
        return self.spends[spend_id]

    def list_spends(self):
        return list(self.spends.values())

    def list_wallet_ids_for_owner(self, principal_type, principal_id):
        wallet_ids = set()
        for wallet in self.wallets.values():
            if wallet["owner_principal_type"] == principal_type and wallet["owner_principal_id"] == principal_id:
                wallet_ids.add(wallet["wallet_id"])
        return wallet_ids

    def list_spends_for_owner(self, principal_type, principal_id):
        wallet_ids = self.list_wallet_ids_for_owner(principal_type, principal_id)
        return [spend for spend in self.spends.values() if spend["wallet_id"] in wallet_ids]

    def create_mixtape(self, payload):
        mixtape = {
            "mixtape_id": "mix_test",
            "title": payload["title"],
            "curator": payload["curator"],
            "cover_image_url": payload.get("cover_image_url"),
            "tracks": payload["tracks"],
            "created_at": "2026-01-01T00:00:00+00:00",
        }
        self.mixtapes[mixtape["mixtape_id"]] = mixtape
        return mixtape

    def list_mixtapes(self):
        return list(self.mixtapes.values())

    def issue_nonce(self, address, message, nonce=None):
        value = nonce or "nonce_test"
        self.nonces[address.lower()] = {"address": address.lower(), "nonce": value, "message": message}
        return value

    def consume_nonce(self, address, nonce):
        record = self.nonces.get(address.lower())
        if not record:
            return None
        if record["nonce"] != nonce:
            return None
        return record

    def create_session(self, token, principal_type, principal_id, ttl_hours=24):
        payload = {
            "token": token,
            "principal_type": principal_type,
            "principal_id": principal_id,
            "created_at": "2026-01-01T00:00:00+00:00",
            "expires_at": "2099-01-01T00:00:00+00:00",
        }
        self.sessions[token] = payload
        return payload

    def get_valid_session(self, token):
        return self.sessions.get(token)

    def ping_firestore(self):
        return True


def test_endpoints_with_firestore_mock(monkeypatch):
    fake = FakeStore()

    monkeypatch.setattr(firestore_ops, "create_wallet", fake.create_wallet)
    monkeypatch.setattr(firestore_ops, "get_wallet", fake.get_wallet)
    monkeypatch.setattr(firestore_ops, "fund_wallet", fake.fund_wallet)
    monkeypatch.setattr(firestore_ops, "save_wallet", fake.save_wallet)
    monkeypatch.setattr(firestore_ops, "upsert_policy", fake.upsert_policy)
    monkeypatch.setattr(firestore_ops, "read_policy", fake.read_policy)
    monkeypatch.setattr(firestore_ops, "create_agent", fake.create_agent)
    monkeypatch.setattr(firestore_ops, "get_agent", fake.get_agent)
    monkeypatch.setattr(firestore_ops, "rotate_agent_key", fake.rotate_agent_key)
    monkeypatch.setattr(firestore_ops, "validate_agent_key", fake.validate_agent_key)
    monkeypatch.setattr(firestore_ops, "create_spend", fake.create_spend)
    monkeypatch.setattr(firestore_ops, "wallet_day_total", fake.wallet_day_total)
    monkeypatch.setattr(firestore_ops, "get_spend", fake.get_spend)
    monkeypatch.setattr(firestore_ops, "update_spend", fake.update_spend)
    monkeypatch.setattr(firestore_ops, "list_spends", fake.list_spends)
    monkeypatch.setattr(firestore_ops, "list_wallet_ids_for_owner", fake.list_wallet_ids_for_owner)
    monkeypatch.setattr(firestore_ops, "list_spends_for_owner", fake.list_spends_for_owner)
    monkeypatch.setattr(firestore_ops, "create_mixtape", fake.create_mixtape)
    monkeypatch.setattr(firestore_ops, "list_mixtapes", fake.list_mixtapes)
    monkeypatch.setattr(firestore_ops, "issue_nonce", fake.issue_nonce)
    monkeypatch.setattr(firestore_ops, "consume_nonce", fake.consume_nonce)
    monkeypatch.setattr(firestore_ops, "create_session", fake.create_session)
    monkeypatch.setattr(firestore_ops, "get_valid_session", fake.get_valid_session)
    monkeypatch.setattr(firestore_ops, "ping_firestore", fake.ping_firestore)
    monkeypatch.setattr(auth_router, "verify_signature", lambda a, m, s: SimpleNamespace(ok=True, reason=""))
    monkeypatch.setattr(auth_router, "verify_firebase_id_token", lambda token: {"uid": "firebase_uid_1"})

    client = TestClient(app)

    health = client.get("/v1/health")
    assert health.status_code == 200
    assert health.json()["status"] == "ok"

    firebase_session = client.post("/v1/auth/firebase-session", json={"id_token": "fake_id_token"})
    assert firebase_session.status_code == 200
    session_token = firebase_session.json()["token"]
    session_headers = {"x-miny-session": session_token}

    wallet = client.post("/v1/wallets", headers=session_headers, json={"name": "Artist", "wallet_type": "artist"})
    assert wallet.status_code == 200
    wallet_id = wallet.json()["wallet_id"]

    policy = client.put(
        f"/v1/policies/{wallet_id}",
        headers=session_headers,
        json={
            "daily_spend_cap": 500,
            "per_tx_limit": 150,
            "category_allowlist": ["marketing"],
            "approval_threshold": 100,
        },
    )
    assert policy.status_code == 200

    agent = client.post("/v1/agents", headers=session_headers, json={"wallet_id": wallet_id, "name": "A1"})
    assert agent.status_code == 200
    api_key = agent.json()["api_key"]

    rotated = client.post("/v1/agents/agt_test/rotate-key", headers=session_headers)
    assert rotated.status_code == 200
    assert rotated.json()["api_key"] == "miny_rotated_key"

    fund = client.post(f"/v1/wallets/{wallet_id}/fund", headers=session_headers, json={"amount": 200})
    assert fund.status_code == 200

    propose = client.post(
        "/v1/spending/propose",
        headers={"x-agent-api-key": api_key, **session_headers},
        json={"wallet_id": wallet_id, "category": "marketing", "merchant": "Indie", "amount": 50},
    )
    assert propose.status_code == 200

    execute = client.post("/v1/spending/spd_test/execute", headers=session_headers)
    assert execute.status_code == 200
    assert execute.json()["status"] == "executed"

    mixtape = client.post(
        "/v1/mixtapes",
        json={
            "title": "Tape",
            "curator": "Curator",
            "tracks": [{"title": "Song", "artist": "Artist", "source": "manual"}],
        },
    )
    assert mixtape.status_code == 200

    nonce = client.get("/v1/auth/nonce/0x1111111111111111111111111111111111111111")
    assert nonce.status_code == 200

    verified = client.post(
        "/v1/auth/verify",
        json={
            "address": "0x1111111111111111111111111111111111111111",
            "nonce": nonce.json()["nonce"],
            "signature": "0xabc",
        },
    )
    assert verified.status_code == 200
    assert verified.json()["token"].startswith("miny_session_")

    assert firebase_session.json()["uid"] == "firebase_uid_1"
