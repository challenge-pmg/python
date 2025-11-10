from sqlalchemy.orm import Session

from app.models import Paciente, StatusPessoa, Usuario


class PacienteRepository:
    @staticmethod
    def create(db: Session, usuario: Usuario, cpf: str, telefone: str | None) -> Paciente:
        paciente = Paciente(usuario_id=usuario.id, cpf=cpf, telefone=telefone, status=StatusPessoa.ATIVO)
        db.add(paciente)
        db.commit()
        db.refresh(paciente)
        return paciente

    @staticmethod
    def list_all(db: Session) -> list[Paciente]:
        return db.query(Paciente).all()

    @staticmethod
    def get(db: Session, paciente_id: int) -> Paciente | None:
        return db.query(Paciente).filter(Paciente.id == paciente_id).one_or_none()

    @staticmethod
    def delete(db: Session, paciente: Paciente) -> None:
        db.delete(paciente)
        db.commit()
