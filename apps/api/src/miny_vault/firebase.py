from __future__ import annotations

import firebase_admin
from firebase_admin import credentials, firestore


def get_firestore_client():
    if not firebase_admin._apps:
        try:
            firebase_admin.initialize_app()
        except Exception:
            firebase_admin.initialize_app(credentials.ApplicationDefault())
    return firestore.client()
