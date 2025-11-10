from fastapi import APIRouter

from app.core.database import warmup_query

router = APIRouter(tags=["Health"])


@router.get("/hello")
def hello():
    return {"status": "ok"}


@router.get("/warmup")
def warmup():
    warmup_query()
    return {"status": "ready"}
