from pydantic import BaseModel, Field

from app.models import StatusPessoa


class PacienteBase(BaseModel):
    nome: str = Field(..., max_length=120)
    email: str
    cpf: str = Field(..., min_length=11, max_length=11)
    telefone: str | None = None
    status: StatusPessoa = StatusPessoa.ATIVO


class PacienteCreate(PacienteBase):
    senha: str = Field(..., min_length=6)


class PacienteUpdate(BaseModel):
    nome: str | None = None
    telefone: str | None = None
    status: StatusPessoa | None = None


class PacienteOut(BaseModel):
    id: int
    usuario_id: int
    nome: str
    cpf: str
    telefone: str | None
    status: StatusPessoa

    class Config:
        from_attributes = True
