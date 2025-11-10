from datetime import datetime

from sqlalchemy.orm import Session

from app.models import Disponibilidade, StatusDisponibilidade


class DisponibilidadeRepository:
    @staticmethod
    def create(db: Session, profissional_id: int, data_hora: datetime) -> Disponibilidade:
        disponibilidade = Disponibilidade(profissional_id=profissional_id, data_hora=data_hora)
        db.add(disponibilidade)
        db.commit()
        db.refresh(disponibilidade)
        return disponibilidade

    @staticmethod
    def get(db: Session, disponibilidade_id: int) -> Disponibilidade | None:
        return db.query(Disponibilidade).filter(Disponibilidade.id == disponibilidade_id).one_or_none()

    @staticmethod
    def list_all(db: Session) -> list[Disponibilidade]:
        return db.query(Disponibilidade).all()

    @staticmethod
    def delete(db: Session, disponibilidade: Disponibilidade) -> None:
        db.delete(disponibilidade)
        db.commit()

    @staticmethod
    def mark_status(db: Session, disponibilidade: Disponibilidade, status: StatusDisponibilidade) -> Disponibilidade:
        disponibilidade.status = status
        db.commit()
        db.refresh(disponibilidade)
        return disponibilidade
