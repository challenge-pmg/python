from datetime import datetime
from enum import Enum

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    Column,
    Date,
    DateTime,
    Enum as SqlEnum,
    ForeignKey,
    Integer,
    String,
    UniqueConstraint,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class RoleEnum(str, Enum):
    PACIENTE = "PACIENTE"
    PROFISSIONAL = "PROFISSIONAL"


class StatusPessoa(str, Enum):
    ATIVO = "ATIVO"
    INATIVO = "INATIVO"


class StatusDisponibilidade(str, Enum):
    LIVRE = "LIVRE"
    RESERVADA = "RESERVADA"


class TipoConsulta(str, Enum):
    PRESENCIAL = "PRESENCIAL"
    TELECONSULTA = "TELECONSULTA"


class StatusConsulta(str, Enum):
    AGENDADA = "AGENDADA"
    REALIZADA = "REALIZADA"
    CANCELADA = "CANCELADA"
    FALTOU = "FALTOU"


class Usuario(Base):
    __tablename__ = "usuario"
    __table_args__ = (CheckConstraint("role IN ('PACIENTE','PROFISSIONAL')", name="ck_usuario_role"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[RoleEnum] = mapped_column(SqlEnum(RoleEnum), nullable=False)
    codigo_funcionario: Mapped[str | None]
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    paciente: Mapped["Paciente"] = relationship(back_populates="usuario", uselist=False)
    profissional: Mapped["Profissional"] = relationship(back_populates="usuario", uselist=False)


class Paciente(Base):
    __tablename__ = "paciente"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"), unique=True)
    cpf: Mapped[str] = mapped_column(String(11), unique=True)
    telefone: Mapped[str | None] = mapped_column(String(20))
    status: Mapped[StatusPessoa] = mapped_column(SqlEnum(StatusPessoa), default=StatusPessoa.ATIVO)

    usuario: Mapped[Usuario] = relationship(back_populates="paciente")
    consultas: Mapped[list["Consulta"]] = relationship(back_populates="paciente")

    @property
    def nome(self) -> str:
        return self.usuario.nome

    @property
    def email(self) -> str:
        return self.usuario.email


class TipoProfissional(Base):
    __tablename__ = "tipo_profissional"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(80), unique=True)

    profissionais: Mapped[list["Profissional"]] = relationship(back_populates="tipo")


class Profissional(Base):
    __tablename__ = "profissional"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuario.id"), unique=True)
    tipo_id: Mapped[int] = mapped_column(ForeignKey("tipo_profissional.id"))
    telefone: Mapped[str | None] = mapped_column(String(20))
    codigo_funcionario: Mapped[str] = mapped_column(String(50), unique=True)
    status: Mapped[StatusPessoa] = mapped_column(SqlEnum(StatusPessoa), default=StatusPessoa.ATIVO)

    usuario: Mapped[Usuario] = relationship(back_populates="profissional")
    tipo: Mapped[TipoProfissional] = relationship(back_populates="profissionais")
    disponibilidades: Mapped[list["Disponibilidade"]] = relationship(back_populates="profissional")
    consultas: Mapped[list["Consulta"]] = relationship(back_populates="profissional")

    @property
    def nome(self) -> str:
        return self.usuario.nome

    @property
    def email(self) -> str:
        return self.usuario.email


class Disponibilidade(Base):
    __tablename__ = "disponibilidade"
    __table_args__ = (
        UniqueConstraint("profissional_id", "data_hora", name="uq_disponibilidade_slot"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    profissional_id: Mapped[int] = mapped_column(ForeignKey("profissional.id"))
    data_hora: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    status: Mapped[StatusDisponibilidade] = mapped_column(SqlEnum(StatusDisponibilidade), default=StatusDisponibilidade.LIVRE)
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    profissional: Mapped[Profissional] = relationship(back_populates="disponibilidades")
    consulta: Mapped["Consulta"] = relationship(back_populates="disponibilidade", uselist=False)


class Consulta(Base):
    __tablename__ = "consulta"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    paciente_id: Mapped[int] = mapped_column(ForeignKey("paciente.id"))
    profissional_id: Mapped[int] = mapped_column(ForeignKey("profissional.id"))
    disponibilidade_id: Mapped[int] = mapped_column(ForeignKey("disponibilidade.id"), unique=True)
    tipo: Mapped[TipoConsulta] = mapped_column(SqlEnum(TipoConsulta), nullable=False)
    status: Mapped[StatusConsulta] = mapped_column(SqlEnum(StatusConsulta), default=StatusConsulta.AGENDADA)
    link_acesso: Mapped[str | None] = mapped_column(String(255))
    observacoes: Mapped[str | None]
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    paciente: Mapped[Paciente] = relationship(back_populates="consultas")
    profissional: Mapped[Profissional] = relationship(back_populates="consultas")
    disponibilidade: Mapped[Disponibilidade] = relationship(back_populates="consulta")
    mensagens: Mapped[list["MensagemAutomatica"]] = relationship(back_populates="consulta")
    feedbacks: Mapped[list["FeedbackConsulta"]] = relationship(back_populates="consulta")
    acessos: Mapped[list["AcessoTeleconsulta"]] = relationship(back_populates="consulta")


class MensagemAutomatica(Base):
    __tablename__ = "mensagem_automatica"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consulta.id"))
    tipo_mensagem: Mapped[str] = mapped_column(String(50))
    horario_envio: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    conteudo: Mapped[str | None] = mapped_column(String(255))

    consulta: Mapped[Consulta] = relationship(back_populates="mensagens")


class FeedbackConsulta(Base):
    __tablename__ = "feedback_consulta"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consulta.id"))
    nota: Mapped[int] = mapped_column(Integer, CheckConstraint("nota between 1 and 5"))
    comentario: Mapped[str | None] = mapped_column(String(255))
    criado_em: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    consulta: Mapped[Consulta] = relationship(back_populates="feedbacks")


class AcessoTeleconsulta(Base):
    __tablename__ = "acesso_teleconsulta"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    consulta_id: Mapped[int] = mapped_column(ForeignKey("consulta.id"))
    horario_acesso: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    resultado: Mapped[str | None] = mapped_column(String(50))

    consulta: Mapped[Consulta] = relationship(back_populates="acessos")
