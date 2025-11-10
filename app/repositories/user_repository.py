from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models import RoleEnum, Usuario


class UserRepository:
    @staticmethod
    def get_by_email(db: Session, email: str) -> Usuario | None:
        return db.query(Usuario).filter(Usuario.email == email).one_or_none()

    @staticmethod
    def create(db: Session, *, nome: str, email: str, senha: str, role: RoleEnum, codigo_funcionario: str | None = None) -> Usuario:
        user = Usuario(
            nome=nome,
            email=email,
            senha_hash=hash_password(senha),
            role=role,
            codigo_funcionario=codigo_funcionario,
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
