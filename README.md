# HC Teleconsulta – FastAPI + Oracle

Replica em Python da API HC Teleconsulta (antes em Quarkus), com FastAPI, SQLAlchemy e Oracle. Entidades mantêm a mesma estrutura: usuário, paciente, profissional, tipos, disponibilidades, consultas, mensagens automáticas, feedback e acesso à teleconsulta.

## Stack
- FastAPI + Uvicorn (REST + docs automáticas `/docs` e `/redoc`)
- SQLAlchemy 2.0 + oracledb (modo thin)
- Estrutura em camadas (`routers`, `services`, `repositories`, `models`)
- Pytest para testes básicos
- Scripts auxiliares (`oracle_setup`, `seed_cli`, `keep_alive`)
- Dockerfile e `render.yaml` para deploy (Render/containers)

## Pré-requisitos
1. Python 3.12
2. Oracle acessível (RM + senha) – usar `database/oracle` para criar/carga
3. `pip install -r requirements.txt`
4. `.env` preenchido (copie `.env.example`)

```ini
DB_USERNAME=RM000000
DB_PASSWORD=senha
DB_DSN=oracle.fiap.com.br:1521/orcl
PROFISSIONAL_ACCESS_CODE=HCPRO123
TELECONSULTA_BASE_URL=https://meet.hc.com/rooms/
ALLOWED_ORIGINS=http://localhost:5173,https://hc-teleconsulta-pg.vercel.app
```

## Scripts úteis
```bash
# aplica create/drop/seed SQL direto no Oracle
python scripts/oracle_setup.py --action create
python scripts/oracle_setup.py --action seed

# popula registros fictícios via ORM
python scripts/seed_cli.py

# job opcional de keep-alive
python scripts/keep_alive.py
```

## Execução local
```bash
uvicorn app.main:app --reload --port 8000
```
Endpoints principais:
- `POST /auth/login`
- CRUD `/pacientes`, `/profissionais` (+ `/profissionais/tipos`), `/disponibilidades`
- `/consultas`, `/consultas/{id}`, `/consultas/{id}/status`
- Health `/hello`, warmup `/warmup` (executa `SELECT 1 FROM dual`)
Regra de negócios:
- Usuário só é `PACIENTE` ou `PROFISSIONAL`
- Profissional exige `codigoFuncionario == PROFISSIONAL_ACCESS_CODE`
- Disponibilidade só remove se `status = LIVRE`
- Consulta sempre referencia um slot; se teleconsulta, link é gerado automaticamente; cancelar/deletar libera slot; listar exige filtro por paciente ou profissional
- Login falha (400) se não houver vínculo paciente/profissional (log registrado)

## Testes
```bash
pytest tests -q
```
`tests/test_auth.py` cobre `/auth/login` (sucesso/erro) e `tests/test_consultas.py` cobre criação/cancelamento de consultas.

## Docker / Deploy
```bash
docker build -t hc-teleconsulta .
docker run --env-file .env -p 8000:8000 hc-teleconsulta
```
`docker-compose.yml` inclui serviço opcional `keepalive`.

### Render
O `render.yaml` cria serviço Python com:
- Build: `pip install -r requirements.txt`
- Start: `gunicorn "app.main:app" -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT`
- Secrets: `DB_USERNAME`, `DB_PASSWORD`, `DB_DSN`
- Variáveis: `PROFISSIONAL_ACCESS_CODE`, `TELECONSULTA_BASE_URL`, `ALLOWED_ORIGINS`

## Estrutura resumida
```
app/
 ├─ core/ (config, database, logging, security)
 ├─ models/ (SQLAlchemy – usuario, paciente, profissional, etc.)
 ├─ schemas/ (Pydantic)
 ├─ repositories/
 ├─ services/
 ├─ routers/ (auth, pacientes, profissionais, disponibilidades, consultas, health)
 └─ main.py
scripts/
 ├─ oracle_setup.py   # create/drop/seed SQL
 ├─ seed_cli.py       # popula dados fictícios via ORM
 └─ keep_alive.py     # job simples pingando /hello
tests/ (Pytest para login e consultas)
Dockerfile, docker-compose.yml, render.yaml
```

Com isso a API HC Teleconsulta está pronta para uso e deploy em Python/Oracle.
