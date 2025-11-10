from pydantic import BaseModel, Field

from app.models import StatusPessoa


class ProfissionalBase(BaseModel):
    nome: str
    email: str
    telefone: str | None = None
    tipo_id: int
    codigo_funcionario: str
    status: StatusPessoa = StatusPessoa.ATIVO


class ProfissionalCreate(ProfissionalBase):
    senha: str = Field(..., min_length=6)


class ProfissionalUpdate(BaseModel):
    telefone: str | None = None
    status: StatusPessoa | None = None


class ProfissionalOut(BaseModel):
    id: int
    usuario_id: int
    nome: str
    email: str
    tipo_id: int
    codigo_funcionario: str
    status: StatusPessoa

    class Config:
        from_attributes = True


class TipoProfissionalOut(BaseModel):
    id: int
    nome: str

    class Config:
        from_attributes = True
