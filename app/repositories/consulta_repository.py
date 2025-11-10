from sqlalchemy.orm import Session

from app.models import Consulta, StatusConsulta, TipoConsulta


class ConsultaRepository:
    @staticmethod
    def create(
        db: Session,
        *,
        paciente_id: int,
        profissional_id: int,
        disponibilidade_id: int,
        tipo: TipoConsulta,
        link_acesso: str | None,
        observacoes: str | None,
    ) -> Consulta:
        consulta = Consulta(
            paciente_id=paciente_id,
            profissional_id=profissional_id,
            disponibilidade_id=disponibilidade_id,
            tipo=tipo,
            link_acesso=link_acesso,
            observacoes=observacoes,
        )
        db.add(consulta)
        db.commit()
        db.refresh(consulta)
        return consulta

    @staticmethod
    def get(db: Session, consulta_id: int) -> Consulta | None:
        return db.query(Consulta).filter(Consulta.id == consulta_id).one_or_none()

    @staticmethod
    def list_by_paciente(db: Session, paciente_id: int) -> list[Consulta]:
        return db.query(Consulta).filter(Consulta.paciente_id == paciente_id).all()

    @staticmethod
    def list_by_profissional(db: Session, profissional_id: int) -> list[Consulta]:
        return db.query(Consulta).filter(Consulta.profissional_id == profissional_id).all()

    @staticmethod
    def update_status(db: Session, consulta: Consulta, status: StatusConsulta) -> Consulta:
        consulta.status = status
        db.commit()
        db.refresh(consulta)
        return consulta

    @staticmethod
    def delete(db: Session, consulta: Consulta) -> None:
        db.delete(consulta)
        db.commit()
