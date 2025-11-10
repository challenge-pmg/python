from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models import RoleEnum
from app.repositories.profissional_repository import ProfissionalRepository
from app.repositories.user_repository import UserRepository
from app.schemas.profissional import ProfissionalCreate, ProfissionalUpdate

settings = get_settings()


class ProfissionalService:
    @staticmethod
    def create(db: Session, payload: ProfissionalCreate):
        if payload.codigo_funcionario != settings.PROFISSIONAL_ACCESS_CODE:
            raise HTTPException(status_code=400, detail="Codigo de acesso invalido")

        existing = UserRepository.get_by_email(db, payload.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email ja cadastrado")

        user = UserRepository.create(
            db,
            nome=payload.nome,
            email=payload.email,
            senha=payload.senha,
            role=RoleEnum.PROFISSIONAL,
            codigo_funcionario=payload.codigo_funcionario,
        )
        return ProfissionalRepository.create(
            db,
            usuario=user,
            tipo_id=payload.tipo_id,
            codigo_funcionario=payload.codigo_funcionario,
            telefone=payload.telefone,
        )

    @staticmethod
    def update(db: Session, profissional_id: int, payload: ProfissionalUpdate):
        profissional = ProfissionalRepository.get(db, profissional_id)
        if not profissional:
            raise HTTPException(status_code=404, detail="Profissional nao encontrado")

        if payload.telefone is not None:
            profissional.telefone = payload.telefone
        if payload.status:
            profissional.status = payload.status

        db.commit()
        db.refresh(profissional)
        return profissional
