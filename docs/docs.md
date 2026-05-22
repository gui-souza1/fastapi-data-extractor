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
│       └── settings.py (faz a leitura das variáveis em .env)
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
Desenvolvimento com FastAPI, entendendo estruturação, processos e frameworks que atuam em sinergia. O projeto atua como uma camada intermediária entre o banco de dados e serviços externos, expondo operações através de uma API. Cada requisição é tratada como uma unidade transacional, garantindo que as interações com o banco sejam executadas de forma consistente e atômica. Dessa forma, o sistema centraliza o acesso aos dados, reduz o acoplamento entre serviços e assegura a integridade das operações realizadas.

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

### PR #3
- Criação de constraint de cadastro:
    - constraint `username` e `email` unique.
- Corrige desalinhamento entre config, runtime e migrations: arquivo .env pega agora a url explicita do database.db pois ele está na raiz do projeto e a plicação roda em src/fastapi_data_extractor. E settings.py é refatorada implementando BASE_DIR para o .env ser resolvido relativo ao settings.py, não ao cwd.
- checar se não existe multiplos bancos: `find . -name "*.db"`
- feat(database.py): arquivo que utiliza yield ao inves de return para manter a seção aberta e a função é get_session() é passada como parametro usando Depends() ao invés de ser instanciada pois assim fica dinamico ao inves de estatico (evita acoplamento)
- muda fixture client() em conftest.py para os testes serem feitos passando oficialmente pelo banco de dados
- altera endpoints seguindo a novo lógica de conexão com o BD sqlite(consulta os dados relativos ao usuario no banco -> caso exista, retorna erro de conflito -> senão, realiza a transação)
- remove schema UserDBSchema pois haviamos criado quando não tinhamos database.(O "BD" era a estrutura de dados de lista)

## PR #4
- **1)** Armazenamento seguro de senhas
 - instalação da lib `pwdlib` usando algoritmo _argon2_ hash
    ```
    Package operations: 5 installs, 0 updates, 0 removals
  - Installing pycparser (3.0)
  - Installing cffi (2.0.0)
  - Installing argon2-cffi-bindings (25.1.0)
  - Installing argon2-cffi (25.1.0)
  - Installing pwdlib (0.3.0)
    ```
 - função de criptografar: get_password_hash()
 - função de verificar: verify_password()
 
- **2)** Autenticação
``` mermaid
sequenceDiagram
    participant Cliente
    participant Servidor

    Cliente->>Servidor: Envia credenciais (e-mail e senha) via formulário OAuth2
    Servidor-->>Cliente: Verifica as credenciais

    alt Credenciais válidas
        Servidor->>Cliente: Envia token JWT
    else Credenciais inválidas
        Servidor->>Cliente: Envio de credenciais erradas
        Servidor-->>Cliente: Retorna um erro!
    end
```

    - criação do endpoint '/token' para retorno do token temporário de permanência na aplicação para o cliente ('datetime.timedelta`)
    - criação **schema de token** e **schema de credenciais**. FastAPI conta com um forms oauth nativo chamado `OAuth2PassWordRequestForm`
    - retorno de erro caso função que valida e-mail e senha retone False para o Hash armazenado. Validação feita ao injetar `Session` com `Depends`
    - instalação da lib `pyjwt` para geração de JWT
- **3)** Autorização
    - O cliente precisa especificar o token no cabeçalho do JWT (Barrer token)
    - instalação da lib `tzdata` para lidarmos com o timezone(fuso-horário 0[padrão: UTC])
    - Alterar endpoints PUT e DELETE para garantir que o cliente tem permissões apenas do seu escopo
- **4)** tests and fixtures
    - Criação do módulo `test_security.py`
    - Altera fixture para salvar a senha encriptada