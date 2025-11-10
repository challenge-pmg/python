from typing import List

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models import Consulta, StatusConsulta
from app.schemas.consulta import ConsultaCreate, ConsultaOut, ConsultaStatusUpdate
from app.services.consulta_service import ConsultaService

router = APIRouter(prefix="/consultas", tags=["Consultas"])


@router.get("", response_model=List[ConsultaOut])
def list_consultas(
    paciente_id: int | None = Query(default=None, alias="pacienteId"),
    profissional_id: int | None = Query(default=None, alias="profissionalId"),
    db: Session = Depends(get_db),
):
    return ConsultaService.list(db, paciente_id=paciente_id, profissional_id=profissional_id)


@router.post("", response_model=ConsultaOut, status_code=201)
def create_consulta(payload: ConsultaCreate, db: Session = Depends(get_db)):
    return ConsultaService.create(
        db,
        paciente_id=payload.paciente_id,
        profissional_id=payload.profissional_id,
        disponibilidade_id=payload.disponibilidade_id,
        tipo=payload.tipo,
        observacoes=payload.observacoes,
    )


@router.get("/{consulta_id}", response_model=ConsultaOut)
def get_consulta(consulta_id: int, db: Session = Depends(get_db)):
    consulta = db.query(Consulta).filter(Consulta.id == consulta_id).one_or_none()
    if not consulta:
        from fastapi import HTTPException, status

        raise HTTPException(status_code=404, detail="Consulta nao encontrada")
    return consulta


@router.patch("/{consulta_id}/status", response_model=ConsultaOut)
def update_status(consulta_id: int, payload: ConsultaStatusUpdate, db: Session = Depends(get_db)):
    return ConsultaService.update_status(db, consulta_id, payload.status)


@router.delete("/{consulta_id}", status_code=204)
def delete_consulta(consulta_id: int, db: Session = Depends(get_db)):
    ConsultaService.delete(db, consulta_id)
