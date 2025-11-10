from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.models import Profissional, TipoProfissional
from app.repositories.profissional_repository import ProfissionalRepository
from app.schemas.profissional import ProfissionalCreate, ProfissionalOut, ProfissionalUpdate, TipoProfissionalOut
from app.services.profissional_service import ProfissionalService

router = APIRouter(prefix="/profissionais", tags=["Profissionais"])


@router.get("", response_model=List[ProfissionalOut])
def list_profissionais(db: Session = Depends(get_db)):
    return db.query(Profissional).options(joinedload(Profissional.usuario)).all()


@router.post("", response_model=ProfissionalOut, status_code=201)
def create_profissional(payload: ProfissionalCreate, db: Session = Depends(get_db)):
    return ProfissionalService.create(db, payload)


@router.put("/{profissional_id}", response_model=ProfissionalOut)
def update_profissional(profissional_id: int, payload: ProfissionalUpdate, db: Session = Depends(get_db)):
    return ProfissionalService.update(db, profissional_id, payload)


@router.get("/tipos", response_model=List[TipoProfissionalOut])
def list_tipos(db: Session = Depends(get_db)):
    tipos = ProfissionalRepository.list_tipos(db)
    return tipos
