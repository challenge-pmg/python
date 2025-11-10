from datetime import datetime

from pydantic import BaseModel

from app.models import StatusDisponibilidade


class DisponibilidadeBase(BaseModel):
    profissional_id: int
    data_hora: datetime


class DisponibilidadeCreate(DisponibilidadeBase):
    pass


class DisponibilidadeOut(BaseModel):
    id: int
    profissional_id: int
    data_hora: datetime
    status: StatusDisponibilidade

    class Config:
        from_attributes = True
