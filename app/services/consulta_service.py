from uuid import uuid4

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import (
    Disponibilidade,
    StatusConsulta,
    StatusDisponibilidade,
    TipoConsulta,
)
from app.repositories.consulta_repository import ConsultaRepository
from app.repositories.disponibilidade_repository import DisponibilidadeRepository

settings = get_settings()


class ConsultaService:
    @staticmethod
    def _build_link(tipo: TipoConsulta) -> str | None:
        if tipo == TipoConsulta.TELECONSULTA:
            return f"{settings.TELECONSULTA_BASE_URL}{uuid4().hex}"
        return None

    @staticmethod
    def _ensure_slot_livre(slot: Disponibilidade) -> None:
        if slot.status != StatusDisponibilidade.LIVRE:
            raise HTTPException(status_code=400, detail="Slot indisponivel")

    @staticmethod
    def create(db: Session, *, paciente_id: int, profissional_id: int, disponibilidade_id: int, tipo: TipoConsulta, observacoes: str | None):
        slot = DisponibilidadeRepository.get(db, disponibilidade_id)
        if not slot:
            raise HTTPException(status_code=404, detail="Disponibilidade nao encontrada")
        ConsultaService._ensure_slot_livre(slot)

        disponibilidade = DisponibilidadeRepository.mark_status(db, slot, StatusDisponibilidade.RESERVADA)

        link = ConsultaService._build_link(tipo)
        try:
            consulta = ConsultaRepository.create(
                db,
                paciente_id=paciente_id,
                profissional_id=profissional_id,
                disponibilidade_id=disponibilidade.id,
                tipo=tipo,
                link_acesso=link,
                observacoes=observacoes,
            )
        except Exception:
            DisponibilidadeRepository.mark_status(db, disponibilidade, StatusDisponibilidade.LIVRE)
            raise
        return consulta

    @staticmethod
    def list(db: Session, *, paciente_id: int | None, profissional_id: int | None):
        if not paciente_id and not profissional_id:
            raise HTTPException(status_code=400, detail="Informe pacienteId ou profissionalId")
        if paciente_id is not None:
            return ConsultaRepository.list_by_paciente(db, paciente_id)
        assert profissional_id is not None
        return ConsultaRepository.list_by_profissional(db, profissional_id)

    @staticmethod
    def update_status(db: Session, consulta_id: int, status_value: StatusConsulta):
        consulta = ConsultaRepository.get(db, consulta_id)
        if not consulta:
            raise HTTPException(status_code=404, detail="Consulta nao encontrada")
        ConsultaRepository.update_status(db, consulta, status_value)
        if status_value in {StatusConsulta.CANCELADA}:
            DisponibilidadeRepository.mark_status(db, consulta.disponibilidade, StatusDisponibilidade.LIVRE)
        return consulta

    @staticmethod
    def delete(db: Session, consulta_id: int):
        consulta = ConsultaRepository.get(db, consulta_id)
        if not consulta:
            raise HTTPException(status_code=404, detail="Consulta nao encontrada")
        DisponibilidadeRepository.mark_status(db, consulta.disponibilidade, StatusDisponibilidade.LIVRE)
        ConsultaRepository.delete(db, consulta)
