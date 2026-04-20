# FastAPI - Fundamentos e Setup profissional
- Para ser direcionado ao repositório do projeto final: <Link_repo_github>

---
**Índice**
1. [Contexto/Motivações](#contextomotivações)
2. [Limitações do Projeto](#Limitações-do-Projeto)
3. [Definições](#Definições)
4. [Funcionalidade e importância de alguns módulos](#Funcionalidade-e-importância-de-alguns-módulos)
5. [Evolução (Por PR)](#evolução-por-pr)

``` bash
FASTAPI-DATA-EXTRACTOR/
├── migrations/
│   └── versions/
│       ├── e8c85aab32e1_create_users_table.py
│   ├── env.py
│   ├── script.py.mako
├── src/
│   └── fastapi_data_extractor/
│       ├── app.py
│       ├── models.py
│       ├── schemas.py
│       └── settings.py
├── tests/
│   ├── conftest.py
│   ├── test_app.py
│   └── test_db.py
├── .coverage
├── .env
├── alembic.ini
├── database.db
└── pyproject.toml
```
---

## Contexto/Motivações
Projeto de desenvolvimento com FastAPI, entendendo estruturação, processos e frameworks que atuam em sinergia.

## Limitações do Projeto
 - A princípio, antes da migração para Postgres, usamos SQLite como banco de dados.
 - Os testes estão interdependentes, mas vamos refatorar.


## Definições
**`/src`** - diretório com a aplicação e os principais módulos.

**`/tests`** - diretório contendo os testes unitários usando pytest.

**`/migrations`** - diretório para migrações e banco de dados evolutivo, criado automáticamente pelo Alembic ao executar `alembic init`.


## Funcionalidade e Importância de alguns módulos
- **app.py**
Importamos o framework FastAPI e libs para lidar com protocolos de internet. Instanciamos o objeto da aplicação e criamos rotas para cada operação CRUD. Usamos as Classes definidas em /schemas.py para determinar a resposta de cada endpoint (serialização).

- **schemas.py**
Definimos aqui os schemas (contratos) da API, responsáveis por validar os dados de entrada e serializar os dados de saída dos endpoints, via Pydantic.O mapeamento para o banco de dados e a persistência do registro será responsabilidade do ORM (SQLAlchemy). Ou seja, os schemas desacoplam a camada de API da camada de BD.
contrato (API)
estado (banco)

- **models.py**
Definimos aqui o modelo da tabela no banco de dados que será compatível com o objeto python.Especificamos colunas, tipos e restrições.

- **settings.py**
Conteúdo que vai ser usado em migrations/env.py para conexão com o BD.

- **env.py**
Script de configuração da migração. Carregado pelos arquivos `settings.py` e `models.py`.

- **/versions**
Pasta onde vão estar versionados os nossos modelos de BD. Analogo aos "commits".

- **database.db** Para agilidade, podemos ver o catalogo do nosso BD pelo shell, usando o comando `pipx run harlequin database.db`. Outra opção é usar a extensão _sqlite viewer_.

## Evolução (Por PR):

### PR #1
- Criação das rotas em app.py
- Criação dos schemas em schemas.py
- Criação Testes unitários:
    - test_create_user
    - test_read_user
    - test_update_user
    - test_delete_user

> Resumo: Criação de rotas CRUD

### PR #2
- Instalação sqlalchemy e alembic (pyproject.toml)
- Criação do diretório /docs 
- Criação de 2 fixtures (/tests/conftest.py)
- Criação database.db (sqlite)
- Criação migrations, alembic.ini (criados automaticamente)
- Criação tests/test_db.py (testes unitários para BD)

> Resumo: Estruturar para migrações e práticas de Banco de Dados evolutivo