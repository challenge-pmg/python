from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Disponibilidade
from app.schemas.disponibilidade import DisponibilidadeCreate, DisponibilidadeOut
from app.services.disponibilidade_service import DisponibilidadeService

router = APIRouter(prefix="/disponibilidades", tags=["Disponibilidades"])


@router.get("", response_model=List[DisponibilidadeOut])
def list_disponibilidades(db: Session = Depends(get_db)):
    return db.query(Disponibilidade).all()


@router.post("", response_model=DisponibilidadeOut, status_code=201)
def create_disponibilidade(payload: DisponibilidadeCreate, db: Session = Depends(get_db)):
    return DisponibilidadeService.create(db, profissional_id=payload.profissional_id, data_hora=payload.data_hora)


@router.delete("/{disponibilidade_id}", status_code=204)
def delete_disponibilidade(disponibilidade_id: int, db: Session = Depends(get_db)):
    DisponibilidadeService.delete(db, disponibilidade_id)
