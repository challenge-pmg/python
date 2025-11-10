"""Populate Oracle with demo data via SQLAlchemy."""

from datetime import datetime, timedelta

from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.core.security import hash_password
from app.models import (
    Disponibilidade,
    Paciente,
    Profissional,
    RoleEnum,
    StatusDisponibilidade,
    StatusPessoa,
    TipoConsulta,
    TipoProfissional,
    Usuario,
)
from app.repositories.consulta_repository import ConsultaRepository
from app.repositories.disponibilidade_repository import DisponibilidadeRepository


def seed() -> None:
    db: Session = SessionLocal()
    try:
        if db.query(Usuario).count():
            print("Base ja contem dados. Seed cancelada.")
            return

        tipos = [TipoProfissional(nome="Clinico Geral"), TipoProfissional(nome="Enfermagem")]
        db.add_all(tipos)
        db.commit()

        user_paciente = Usuario(
            nome="Ana Paciente",
            email="ana.paciente@hc.com",
            senha_hash=hash_password("123456"),
            role=RoleEnum.PACIENTE,
        )
        user_profissional = Usuario(
            nome="Dr. Bruno",
            email="bruno.medico@hc.com",
            senha_hash=hash_password("123456"),
            role=RoleEnum.PROFISSIONAL,
            codigo_funcionario="HCPRO123",
        )
        db.add_all([user_paciente, user_profissional])
        db.commit()
        db.refresh(user_paciente)
        db.refresh(user_profissional)

        paciente = Paciente(usuario_id=user_paciente.id, cpf="12345678901", telefone="11999999999", status=StatusPessoa.ATIVO)
        profissional = Profissional(
            usuario_id=user_profissional.id,
            tipo_id=tipos[0].id,
            codigo_funcionario="HCPRO123",
            status=StatusPessoa.ATIVO,
        )
        db.add_all([paciente, profissional])
        db.commit()
        db.refresh(paciente)
        db.refresh(profissional)

        slot = Disponibilidade(
            profissional_id=profissional.id,
            data_hora=datetime.utcnow() + timedelta(days=1),
            status=StatusDisponibilidade.LIVRE,
        )
        db.add(slot)
        db.commit()
        db.refresh(slot)

        ConsultaRepository.create(
            db,
            paciente_id=paciente.id,
            profissional_id=profissional.id,
            disponibilidade_id=slot.id,
            tipo=TipoConsulta.TELECONSULTA,
            link_acesso=None,
            observacoes=None,
        )
        print("Seed concluida.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
