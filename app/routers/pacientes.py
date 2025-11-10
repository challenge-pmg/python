from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.paciente import PacienteCreate, PacienteOut, PacienteUpdate
from app.services.paciente_service import PacienteService

router = APIRouter(prefix="/pacientes", tags=["Pacientes"])


@router.get("", response_model=List[PacienteOut])
def list_pacientes(db: Session = Depends(get_db)):
    return PacienteService.list_all(db)


@router.post("", response_model=PacienteOut, status_code=201)
def create_paciente(payload: PacienteCreate, db: Session = Depends(get_db)):
    return PacienteService.create(db, payload)


@router.put("/{paciente_id}", response_model=PacienteOut)
def update_paciente(paciente_id: int, payload: PacienteUpdate, db: Session = Depends(get_db)):
    return PacienteService.update(db, paciente_id, payload)


@router.delete("/{paciente_id}", status_code=204)
def delete_paciente(paciente_id: int, db: Session = Depends(get_db)):
    PacienteService.delete(db, paciente_id)
