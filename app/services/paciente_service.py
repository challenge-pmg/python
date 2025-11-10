from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from sqlalchemy.orm import joinedload

from app.models import Paciente, RoleEnum
from app.repositories.paciente_repository import PacienteRepository
from app.repositories.user_repository import UserRepository
from app.schemas.paciente import PacienteCreate, PacienteUpdate


class PacienteService:
    @staticmethod
    def create(db: Session, payload: PacienteCreate):
        existing = UserRepository.get_by_email(db, payload.email)
        if existing:
            raise HTTPException(status_code=400, detail="Email ja cadastrado")

        user = UserRepository.create(
            db,
            nome=payload.nome,
            email=payload.email,
            senha=payload.senha,
            role=RoleEnum.PACIENTE,
        )
        return PacienteRepository.create(db, usuario=user, cpf=payload.cpf, telefone=payload.telefone)

    @staticmethod
    def list_all(db: Session):
        return db.query(Paciente).options(joinedload(Paciente.usuario)).all()

    @staticmethod
    def update(db: Session, paciente_id: int, payload: PacienteUpdate):
        paciente = PacienteRepository.get(db, paciente_id)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente nao encontrado")

        if payload.nome:
            paciente.usuario.nome = payload.nome
        if payload.telefone is not None:
            paciente.telefone = payload.telefone
        if payload.status:
            paciente.status = payload.status

        db.commit()
        db.refresh(paciente)
        return paciente

    @staticmethod
    def delete(db: Session, paciente_id: int):
        paciente = PacienteRepository.get(db, paciente_id)
        if not paciente:
            raise HTTPException(status_code=404, detail="Paciente nao encontrado")
        PacienteRepository.delete(db, paciente)
