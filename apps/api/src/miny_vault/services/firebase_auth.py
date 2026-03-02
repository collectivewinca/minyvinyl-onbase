from __future__ import annotations

from firebase_admin import auth


def verify_firebase_id_token(id_token: str) -> dict:
    decoded = auth.verify_id_token(id_token)
    return decoded
