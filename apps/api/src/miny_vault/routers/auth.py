from base64 import urlsafe_b64encode
from hashlib import sha256
from secrets import token_urlsafe

from fastapi import APIRouter, HTTPException

from miny_vault.schemas.models import AuthNonceOut, AuthVerifyIn, AuthVerifyOut, FirebaseSessionIn, FirebaseSessionOut
from miny_vault.services import firestore_ops
from miny_vault.services.firebase_auth import verify_firebase_id_token
from miny_vault.services.siwe import build_signin_message, verify_signature

router = APIRouter(prefix="/auth", tags=["auth"])


@router.get("/nonce/{address}", response_model=AuthNonceOut)
def get_nonce(address: str) -> dict:
    nonce = token_urlsafe(16)
    message = build_signin_message(address, nonce)
    firestore_ops.issue_nonce(address, message, nonce=nonce)
    return {"address": address, "nonce": nonce, "message": message}


@router.post("/verify", response_model=AuthVerifyOut)
def verify_signature_route(payload: AuthVerifyIn) -> dict:
    nonce_record = firestore_ops.consume_nonce(payload.address, payload.nonce)
    if not nonce_record:
        raise HTTPException(status_code=401, detail="Invalid nonce")
    verified = verify_signature(payload.address, nonce_record["message"], payload.signature)
    if not verified.ok:
        raise HTTPException(status_code=401, detail=f"Signature verification failed: {verified.reason}")
    signed = f"{payload.address.lower()}:{payload.signature}:{payload.nonce}".encode("utf-8")
    token = urlsafe_b64encode(sha256(signed).digest()).decode("utf-8").rstrip("=")
    full_token = f"miny_session_{token}"
    firestore_ops.create_session(full_token, "address", payload.address.lower())
    return {"token": full_token, "address": payload.address.lower()}


@router.post("/firebase-session", response_model=FirebaseSessionOut)
def firebase_session(payload: FirebaseSessionIn) -> dict:
    try:
        decoded = verify_firebase_id_token(payload.id_token)
    except Exception as exc:
        raise HTTPException(status_code=401, detail=f"Invalid Firebase ID token: {exc}") from exc
    uid = str(decoded.get("uid", ""))
    if not uid:
        raise HTTPException(status_code=401, detail="Firebase token missing uid")
    signed = f"firebase:{uid}:{payload.id_token[:24]}".encode("utf-8")
    token = urlsafe_b64encode(sha256(signed).digest()).decode("utf-8").rstrip("=")
    full_token = f"miny_firebase_{token}"
    firestore_ops.create_session(full_token, "firebase_uid", uid)
    return {"token": full_token, "uid": uid}
