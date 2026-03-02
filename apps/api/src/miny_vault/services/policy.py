from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal


def evaluate_policy(policy: dict, spend: dict, todays_total: Decimal) -> str:
    if spend["amount"] > policy["per_tx_limit"]:
        return "rejected"
    if spend["category"] not in policy["category_allowlist"]:
        return "rejected"
    if todays_total + spend["amount"] > policy["daily_spend_cap"]:
        return "rejected"
    if spend["amount"] > policy["approval_threshold"]:
        return "needs_approval"
    return "approved"


def same_day(a: datetime, b: datetime) -> bool:
    return a.astimezone(timezone.utc).date() == b.astimezone(timezone.utc).date()
