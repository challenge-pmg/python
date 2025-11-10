from sqlalchemy.orm import Session

from app.models import Profissional, StatusPessoa, TipoProfissional, Usuario


class ProfissionalRepository:
    @staticmethod
    def list_tipos(db: Session) -> list[TipoProfissional]:
        return db.query(TipoProfissional).order_by(TipoProfissional.nome).all()

    @staticmethod
    def create(
        db: Session,
        *,
        usuario: Usuario,
        tipo_id: int,
        codigo_funcionario: str,
        telefone: str | None,
    ) -> Profissional:
        profissional = Profissional(
            usuario_id=usuario.id,
            tipo_id=tipo_id,
            telefone=telefone,
            codigo_funcionario=codigo_funcionario,
            status=StatusPessoa.ATIVO,
        )
        db.add(profissional)
        db.commit()
        db.refresh(profissional)
        return profissional

    @staticmethod
    def get(db: Session, profissional_id: int) -> Profissional | None:
        return db.query(Profissional).filter(Profissional.id == profissional_id).one_or_none()
