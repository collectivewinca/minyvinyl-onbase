from fastapi import APIRouter

from miny_vault.schemas.models import MixtapeCreate, MixtapeOut
from miny_vault.services import firestore_ops

router = APIRouter(prefix="/mixtapes", tags=["mixtapes"])


@router.post("", response_model=MixtapeOut)
def create_mixtape(payload: MixtapeCreate) -> dict:
    return firestore_ops.create_mixtape(payload.model_dump())


@router.get("", response_model=list[MixtapeOut])
def list_mixtapes() -> list[dict]:
    return firestore_ops.list_mixtapes()
