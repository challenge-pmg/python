from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    email: EmailStr
    senha: str


class LoginResponse(BaseModel):
    usuarioId: int
    role: str
    pacienteId: int | None = None
    profissionalId: int | None = None
