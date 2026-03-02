from fastapi import APIRouter

from miny_vault.services import firestore_ops

router = APIRouter(tags=["health"])


@router.get("/health")
def health() -> dict[str, object]:
    firestore_ok = firestore_ops.ping_firestore()
    return {
        "status": "ok" if firestore_ok else "degraded",
        "services": {"firestore": "ok" if firestore_ok else "unavailable"},
    }
