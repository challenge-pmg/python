from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models import StatusDisponibilidade
from app.repositories.disponibilidade_repository import DisponibilidadeRepository


class DisponibilidadeService:
    @staticmethod
    def create(db: Session, *, profissional_id: int, data_hora):
        return DisponibilidadeRepository.create(db, profissional_id, data_hora)

    @staticmethod
    def delete(db: Session, disponibilidade_id: int):
        disponibilidade = DisponibilidadeRepository.get(db, disponibilidade_id)
        if not disponibilidade:
            raise HTTPException(status_code=404, detail="Disponibilidade nao encontrada")
        if disponibilidade.status != StatusDisponibilidade.LIVRE:
            raise HTTPException(status_code=400, detail="Apenas slots LIVRE podem ser removidos")
        DisponibilidadeRepository.delete(db, disponibilidade)
