# Projeto Python - Sprint 4 (Challenge PMG)

Aplicacao que evolui o entregavel da sprint 3 com persistencia em banco, menus completos, exportacao em JSON, consumo de API publica e sincronismo com o front-end via API Flask.

## Estrutura do repositorio
- `app/` -> backend compartilhado entre CLI e Flask (`db`, `models`, `crud`, `api`, integracoes Oracle).
- `legacy/sprint3/` -> todo o material da sprint anterior organizado (subpastas `crud`, `db`, `menus`, `models`, `utils`).
- `scripts/` -> automacoes (`seed.py`, `oracle_setup.py`) e pacote auxiliar.
- `database/oracle/` -> scripts SQL (`create`, `drop`, `carga`) usados pelo `oracle_setup`.
- `data/` -> pasta para artefatos locais (mantida apenas com `.gitkeep`; sem banco versionado).
- `main.py` -> menu CLI (CRUD + integracoes).
- `.env.example` -> modelo com as variaveis Oracle; crie o seu `.env` copiando esse arquivo (o `.env` real foi removido do controle de versao).

## Pre-requisitos
1. Python 3.12/3.13.
2. Ambiente virtual ativo (`python -m venv .venv && .venv\\Scripts\\activate` no Windows).
3. Dependencias instaladas: `pip install -r requirements.txt` (inclui `oracledb`, nao precisa de Instant Client porque usamos o driver em modo thin).
4. Acesso ao Oracle institucional (credenciais RM + senha) e permissao para executar os scripts `create/drop/seed`.

## Banco de dados (Oracle por padrao)
- `DB_VENDOR` agora assume `oracle` como valor padrao.
- Configure o `.env` (copiando `.env.example`) com:
  ```
  DB_VENDOR=oracle
  ORACLE_USER=RM000000
  ORACLE_PASSWORD=*****
  ORACLE_DSN=oracle.fiap.com.br:1521/orcl
  ```
- Rode os scripts de criacao/carga diretamente no Oracle:
  ```
  python scripts/oracle_setup.py --action drop   # opcional
  python scripts/oracle_setup.py --action create
  python scripts/oracle_setup.py --action seed
  ```
  Eles utilizam os arquivos em `database/oracle/`.
- A CLI/API consome o mesmo banco Oracle. Se precisar, ainda e possivel usar SQLite definindo `DB_VENDOR=sqlite`, `DATA_DIR` e `SQLITE_DB_PATH`, mas esse fluxo nao e mais o padrao do projeto.

## Menu CLI (CRUD + integracoes)
```
python main.py
```
Recursos atendidos:
- **Menu principal** -> submenus para `Pacientes` (listar, consultar ID, inserir, atualizar, excluir) e `Integracoes`.
- **Integracoes** -> exportar JSON, consumir API publica (Dog API), consultar o backend Flask e disparar os scripts Oracle (`create/drop/seed`) sem sair da CLI.
- Todos os comandos usam o mesmo banco Oracle que a API web, garantindo que alteracoes feitas no CLI aparecam automaticamente no front-end e vice-versa.

## Exportacao de consultas para JSON
No submenu de integracoes escolha a opcao 1. O arquivo padrao e salvo em `exports/pacientes.json`, mas pode ser customizado na hora.

## Consumo de API publica
A opcao 2 do submenu de integracoes usa `https://dog.ceo/api/breeds/image/random`, exibindo a URL da imagem retornada. A chamada pode ser reutilizada no video como comprovacao de integracao externa (20 pts).

## API Flask (backend para o front-end)
```
set FLASK_APP=app.api
flask run --port 5001  # recomendado para nao colidir com outras aplicacoes
```
Endpoints principais:
- `GET /api/pacientes` -> lista geral.
- `GET /api/pacientes/<id>` -> consulta por ID.
- `POST /api/pacientes` -> cria.
- `PUT /api/pacientes/<id>` -> atualiza.
- `DELETE /api/pacientes/<id>` -> exclui.
- `GET /api/health` -> health-check para automacao/monitoramento.
- Rotas extras Oracle (`/api/oracle/*`) reutilizam `app/oracle_crud.py` para quem tiver acesso ao banco institucional.

O front-end (React/Vue/etc.) so precisa apontar para `http://localhost:5001/api/pacientes`. Como CLI e API compartilham o mesmo Oracle, qualquer alteracao refletira imediatamente entre as camadas.

## Publicando no Render
Este repositorio ja possui:
- `requirements.txt` com o `gunicorn` adicionado;
- `Procfile` com o comando `web: gunicorn "app.api:create_app()" --log-file -`;
- `render.yaml` descrevendo um servico Python com `buildCommand` e `startCommand` prontos.

Passos sugeridos:
1. Faca o push para o GitHub.
2. No painel do Render, crie um novo servico Web apontando para o repositorio.
3. Render detectara o `render.yaml`; confirme os comandos sugeridos ou, manualmente, defina:
   - Build: `pip install -r requirements.txt`
   - Start: `gunicorn "app.api:create_app()" --bind 0.0.0.0:$PORT --log-file -`
4. Configure as variaveis de ambiente indicadas no `render.yaml` (ou direto no painel):
   - `DB_VENDOR=oracle`
   - `ORACLE_USER`, `ORACLE_PASSWORD`, `ORACLE_DSN` (no Render recomendamos criar secrets com os nomes `oracle-user`, `oracle-password`, `oracle-dsn`, pois o `render.yaml` ja referencia esses secrets).
5. Se for usar SQLite por algum motivo, substitua `DB_VENDOR` e inclua `DATA_DIR`/`SQLITE_DB_PATH`, mas lembre-se de ajustar o servico manualmente.

> Observacao: o storage do Render e efemero em deploys gratuitos. Se precisar de persistencia entre releases, considere um Postgres gerenciado ou configure volumes persistentes.

## Video de ate 7 minutos
Checklist sugerido para gravacao:
1. Slides rapidos com nomes da equipe e resumo da ideia.
2. Demonstracao do menu principal -> submenu Pacientes (cadastrar, listar, atualizar, excluir).
3. Exportacao em JSON e abertura do arquivo.
4. Consumo da API publica.
5. Execucao do front-end consumindo `GET/POST/PUT/DELETE` para provar o sincronismo (mostrar que um dado criado no CLI aparece na tela e vice-versa).
6. Trecho final com explicacao do codigo (mostrar `app/db.py`, `app/crud.py`, `app/api.py`, `main.py`).

## Proximos passos / testes
- Rodar `python scripts/seed.py` antes das demos para ter dados iniciais.
- Executar `python main.py` e percorrer todos os fluxos do CRUD.
- Subir o Flask (`flask run --port 5001`) e validar com um front-end ou via `curl/Postman`.
- Se Oracle estiver disponivel, testar `python test_oracle.py` para checar as permissoes de leitura/escrita.
