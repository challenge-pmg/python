import logging

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.security import verify_password
from app.models import RoleEnum
from app.repositories.user_repository import UserRepository

settings = get_settings()
logger = logging.getLogger(__name__)


class AuthService:
    @staticmethod
    def login(db: Session, *, email: str, senha: str) -> dict:
        user = UserRepository.get_by_email(db, email)
        if not user or not verify_password(senha, user.senha_hash):
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credenciais invalidas")

        if user.role == RoleEnum.PACIENTE and not user.paciente:
            logger.warning("Login sem vinculo de paciente para usuario %s", user.email)
            raise HTTPException(status_code=400, detail="Usuario sem paciente vinculado")

        if user.role == RoleEnum.PROFISSIONAL and not user.profissional:
            logger.warning("Login sem vinculo de profissional para usuario %s", user.email)
            raise HTTPException(status_code=400, detail="Usuario sem profissional vinculado")

        return {
            "usuarioId": user.id,
            "role": user.role.value,
            "pacienteId": user.paciente.id if user.paciente else None,
            "profissionalId": user.profissional.id if user.profissional else None,
        }
