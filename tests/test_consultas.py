from datetime import datetime, timedelta

from app.core.security import hash_password
from app.models import (
    Disponibilidade,
    Paciente,
    Profissional,
    RoleEnum,
    StatusConsulta,
    StatusDisponibilidade,
    TipoConsulta,
    TipoProfissional,
    Usuario,
)


def create_entities(db_session):
    tipo = TipoProfissional(nome="Clinico")
    db_session.add(tipo)
    db_session.commit()

    user_paciente = Usuario(
        nome="Paciente",
        email="pac@test.com",
        senha_hash=hash_password("123456"),
        role=RoleEnum.PACIENTE,
    )
    user_prof = Usuario(
        nome="Medico",
        email="doc@test.com",
        senha_hash=hash_password("123456"),
        role=RoleEnum.PROFISSIONAL,
        codigo_funcionario="CODE",
    )
    db_session.add_all([user_paciente, user_prof])
    db_session.commit()

    paciente = Paciente(usuario_id=user_paciente.id, cpf="98765432100")
    profissional = Profissional(
        usuario_id=user_prof.id,
        tipo_id=tipo.id,
        telefone="11988887777",
        codigo_funcionario="CODE",
    )
    db_session.add_all([paciente, profissional])
    db_session.commit()

    slot = Disponibilidade(
        profissional_id=profissional.id,
        data_hora=datetime.utcnow() + timedelta(days=1),
        status=StatusDisponibilidade.LIVRE,
    )
    db_session.add(slot)
    db_session.commit()

    return paciente, profissional, slot


def test_cria_consulta_teleconsulta(client, db_session):
    paciente, profissional, slot = create_entities(db_session)

    payload = {
        "paciente_id": paciente.id,
        "profissional_id": profissional.id,
        "disponibilidade_id": slot.id,
        "tipo": TipoConsulta.TELECONSULTA.value,
        "observacoes": "Teste",
    }
    resp = client.post("/consultas", json=payload)
    assert resp.status_code == 201, resp.text
    body = resp.json()
    assert body["link_acesso"] is not None


def test_cancela_consulta_libera_slot(client, db_session):
    paciente, profissional, slot = create_entities(db_session)
    payload = {
        "paciente_id": paciente.id,
        "profissional_id": profissional.id,
        "disponibilidade_id": slot.id,
        "tipo": TipoConsulta.PRESENCIAL.value,
        "observacoes": None,
    }
    resp = client.post("/consultas", json=payload)
    consulta_id = resp.json()["id"]

    status_resp = client.patch(f"/consultas/{consulta_id}/status", json={"status": StatusConsulta.CANCELADA.value})
    assert status_resp.status_code == 200

    updated_slot = db_session.get(Disponibilidade, slot.id)
    assert updated_slot.status == StatusDisponibilidade.LIVRE
