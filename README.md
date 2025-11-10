# Projeto Python - Sprint 4 (Challenge PMG)

Aplicacao que evolui o entregavel da sprint 3 com persistencia em banco, menus completos, exportacao em JSON, consumo de API publica e sincronismo com o front-end via API Flask.

## Estrutura do repositorio
- `app/` -> backend compartilhado entre CLI e Flask (`db`, `models`, `crud`, `api`, integracoes Oracle).
- `legacy/sprint3/` -> todo o material da sprint anterior organizado (subpastas `crud`, `db`, `menus`, `models`, `utils`).
- `scripts/` -> automacoes (`seed.py`, `oracle_setup.py`) e pacote auxiliar.
- `database/oracle/` -> scripts SQL (`create`, `drop`, `carga`) usados pelo `oracle_setup`.
- `data/` -> pasta de armazenamento local (mantida no repo apenas com `.gitkeep`; o arquivo `data.db` e gerado em tempo de execucao).
- `main.py` -> menu CLI (CRUD + integracoes).
- `.env`, `.env.example` -> configuracao de credenciais (SQLite por padrao; Oracle opcional).

## Pre-requisitos
1. Python 3.12/3.13.
2. Ambiente virtual ativo (`python -m venv .venv && .venv\\Scripts\\activate` no Windows).
3. Dependencias instaladas: `pip install -r requirements.txt`
   - Para usar Oracle, instale tambem `pip install oracledb` e configure o Instant Client.

## Banco de dados
- Por padrao `DB_VENDOR=sqlite` e os dados ficam em `data/data.db`. A funcao `create_tables()` cria automaticamente a tabela `paciente` (id, nome, idade, cidade, telefone, timestamps).
- Para apontar para Oracle, defina `DB_VENDOR=oracle` no `.env` e preencha `ORACLE_USER`, `ORACLE_PASSWORD`, `ORACLE_DSN`. Nesse modo o CLI nao cria tabelas - espera que ja existam.
- Execute `python scripts/seed.py` para inserir dados de demonstracao (a seed eh idempotente).
- Para preparar o Oracle institucional, rode:
  - `python scripts/oracle_setup.py --action drop` (opcional para limpar)
  - `python scripts/oracle_setup.py --action create`
  - `python scripts/oracle_setup.py --action seed`
  Esses comandos utilizam os arquivos `create_pgr_sprint4.sql`, `drop_pgr_sprint4.sql` e `carga_dados.sql` que agora ficam em `database/oracle`.

## Menu CLI (CRUD + integracoes)
```
python main.py
```
Recursos atendidos:
- **Menu principal** -> submenus para `Pacientes` (listar, consultar ID, inserir, atualizar, excluir) e `Integracoes`.
- **Integracoes** -> exportar JSON, consumir API publica (Dog API), consultar o backend Flask e disparar os scripts Oracle (`create/drop/seed`) sem sair da CLI.
- Todos os comandos usam o mesmo banco que a API web, garantindo que alteracoes feitas no CLI aparecam automaticamente no front-end e vice-versa.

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

O front-end (React/Vue/etc.) so precisa apontar para `http://localhost:5001/api/pacientes`. Como CLI e API compartilham `data/data.db`, qualquer alteracao refletira imediatamente entre as duas camadas.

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
4. Configure as variaveis de ambiente indicadas no `render.yaml`:
   - `DB_VENDOR=sqlite` (padrao)
   - `DATA_DIR=/opt/render/project/src/data` para manter o banco dentro da aplicacao.
5. Opcional: adicione variaveis complementares (`ORACLE_*`) se for conectar no banco institucional.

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
