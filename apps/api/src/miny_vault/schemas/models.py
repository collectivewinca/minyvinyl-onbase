from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, Field


WalletType = Literal["artist", "agent", "campaign"]
SpendStatus = Literal["proposed", "needs_approval", "approved", "rejected", "executed"]


class WalletCreate(BaseModel):
    name: str
    wallet_type: WalletType


class WalletOut(BaseModel):
    wallet_id: str
    name: str
    wallet_type: WalletType
    fiat_available: Decimal
    fiat_reserved: Decimal
    onchain_usdc: Decimal
    created_at: datetime


class FundRequest(BaseModel):
    amount: Decimal = Field(gt=0)


class PolicyIn(BaseModel):
    daily_spend_cap: Decimal = Field(gt=0)
    per_tx_limit: Decimal = Field(gt=0)
    category_allowlist: list[str]
    approval_threshold: Decimal = Field(gt=0)


class AgentCreate(BaseModel):
    wallet_id: str
    name: str


class AgentOut(BaseModel):
    agent_id: str
    wallet_id: str
    name: str
    api_key: str


class AgentRotateOut(BaseModel):
    agent_id: str
    wallet_id: str
    name: str
    api_key: str
    rotated_at: datetime


class SpendCreate(BaseModel):
    wallet_id: str
    category: str
    merchant: str
    amount: Decimal = Field(gt=0)
    note: str | None = None


class SpendOut(BaseModel):
    spend_id: str
    wallet_id: str
    category: str
    merchant: str
    amount: Decimal
    status: SpendStatus
    note: str | None = None
    created_at: datetime


class StrategyOut(BaseModel):
    strategy_id: str
    title: str
    category: str
    teaser: str


class StrategyDetailOut(StrategyOut):
    details: str


class NfcHashRequest(BaseModel):
    uid: str


class NfcHashOut(BaseModel):
    uid: str
    card_hash: str


class CounterfactualRequest(BaseModel):
    card_hash: str


class CounterfactualOut(BaseModel):
    card_hash: str
    chain_id: int
    predicted_account: str


class MixtapeTrack(BaseModel):
    title: str
    artist: str
    source: Literal["manual", "youtube", "spotify", "apple", "discogs", "lastfm"] = "manual"
    source_url: str | None = None


class MixtapeCreate(BaseModel):
    title: str
    curator: str
    cover_image_url: str | None = None
    tracks: list[MixtapeTrack]


class MixtapeOut(BaseModel):
    mixtape_id: str
    title: str
    curator: str
    cover_image_url: str | None = None
    tracks: list[MixtapeTrack]
    created_at: datetime


class AuthNonceOut(BaseModel):
    address: str
    nonce: str
    message: str


class AuthVerifyIn(BaseModel):
    address: str
    nonce: str
    signature: str


class AuthVerifyOut(BaseModel):
    token: str
    address: str


class FirebaseSessionIn(BaseModel):
    id_token: str


class FirebaseSessionOut(BaseModel):
    token: str
    uid: str
