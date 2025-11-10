from datetime import datetime

from pydantic import BaseModel, Field

from app.models import StatusConsulta, TipoConsulta


class ConsultaBase(BaseModel):
    paciente_id: int
    profissional_id: int
    disponibilidade_id: int
    tipo: TipoConsulta
    observacoes: str | None = Field(default=None, max_length=255)


class ConsultaCreate(ConsultaBase):
    pass


class ConsultaStatusUpdate(BaseModel):
    status: StatusConsulta


class ConsultaOut(BaseModel):
    id: int
    paciente_id: int
    profissional_id: int
    disponibilidade_id: int
    tipo: TipoConsulta
    status: StatusConsulta
    link_acesso: str | None
    criado_em: datetime

    class Config:
        from_attributes = True
