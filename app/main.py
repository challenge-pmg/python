from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import get_settings
from app.core.logging import configure_logging
from app.routers import auth, consultas, disponibilidades, health, pacientes, profissionais

configure_logging()
settings = get_settings()

app = FastAPI(title="HC Teleconsulta API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(pacientes.router)
app.include_router(profissionais.router)
app.include_router(disponibilidades.router)
app.include_router(consultas.router)


@app.get("/")
def root():
    return {"name": "HC Teleconsulta API"}
