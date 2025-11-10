from app.core.security import hash_password
from app.models import Paciente, RoleEnum, Usuario


def test_login_success(client, db_session):
    user = Usuario(
        nome="Paciente",
        email="paciente@test.com",
        senha_hash=hash_password("123456"),
        role=RoleEnum.PACIENTE,
    )
    db_session.add(user)
    db_session.commit()
    paciente = Paciente(usuario_id=user.id, cpf="12345678901")
    db_session.add(paciente)
    db_session.commit()

    response = client.post("/auth/login", json={"email": "paciente@test.com", "senha": "123456"})
    assert response.status_code == 200
    body = response.json()
    assert body["usuarioId"] == user.id
    assert body["pacienteId"] == paciente.id


def test_login_sem_vinculo(client, db_session):
    user = Usuario(
        nome="Sem Vinculo",
        email="semvinculo@test.com",
        senha_hash=hash_password("123456"),
        role=RoleEnum.PACIENTE,
    )
    db_session.add(user)
    db_session.commit()

    response = client.post("/auth/login", json={"email": "semvinculo@test.com", "senha": "123456"})
    assert response.status_code == 400
