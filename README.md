
# poetry config virtualenvs.in-project true

### As ferramentas de desenvolvimetno escolhidas são:

**taskipy**: ferramenta usada para criação de comandos. Como executar a aplicação, rodar os testes, etc.
**pytest**: ferramenta para escrever e executar testes
**ruff**: Uma ferramenta que tem duas funções no nosso código:
    Um analisador estático de código (um linter), para dizer se não estamos infringindo alguma boa prática de programação;
    Um formatador de código. Para seguirmos um estilo único de código. Vamos nos basear na PEP-8.
OBS:Para instalar essas ferramentas que usaremos em desenvolvimento, podemos usar um grupo (--group dev) do poetry focado nelas, para não serem instaladas quando nossa aplicação estiver em produção:

`poetry add --group dev pytest pytest-cov taskipy ruff`

### Adicionar ao pyproject.toml:
[tool.ruff]
line-length = 79
extend-exclude = ['migrations']

**Linter**
![Minha imagem](linter_ruff.png)
[tool.ruff.lint]
preview = true
select = ['I', 'F', 'E', 'W', 'PL', 'PT']

[tool.ruff.format]
preview = true
quote-style = 'single'

[tool.pytest.ini_options]
pythonpath = "."
addopts = '-p no:warnings'

**taskipy**
OBS: `pre_task_x`, `task_x`, `post_task_x`
![Minha imagem](taskipy.png)
[tool.taskipy.tasks]
lint = 'ruff check'
pre_format = 'ruff check --fix'
format = 'ruff format'
run = 'fastapi dev app.py'
pre_test_v = 'task lint'
test_v = 'pytest --cov=fastapi_data_extractor -v'
test_vv = 'pytest -s -x --cov=src\fastapi_data_extractor/ -vv'
coverage = 'coverage html'

### Subir repo para github
pipx run ignr -p python > .gitignore
git init .
gh auth
gh repo create
git add., git commit
git branch -m master main
git push --set-upstream origin main 
**->** analogia a um rio: 
- upstream(**m**ontante) = direção até a nascente (**m**ain, fonte dos dados)
- downstream(jusante) = direção até a foz (para onde o dado vai ser usado)


sequenceDiagram
    participant Cliente
    participant Servidor

    Cliente->>Servidor: Requisição HTTP (GET, POST, PUT, DELETE)
    Note right of Servidor: Processa a requisição

    Servidor-->>Cliente: Resposta HTTP (Código de Status)
    Note left of Cliente: Processa a resposta

    Cliente->>Servidor: Requisição HTTP com JSON (POST, PUT)
    Note right of Servidor: Processa a requisição e o JSON

    Servidor-->>Cliente: Resposta HTTP com JSON
    Note left of Cliente: Processa a resposta e o JSON


## SQL Alchemy (toolkit)
SUPORTA:
- Programação Async e Sync
- Anotações de tipos e forma dinâmica
- Implementa DBAPI (api padrão para todos os bancos de dados)
- Suporta CPython e Pypy (2 interpretadores mais usados em python)
- Camada de ORM
- Sistema de plugins e eventos

**ferrramentas de suporte:**
aiolite: usar sqlite async
psycopg-binary: mostrar diferença quando usamos driver postgres








## Migrações e bancos de dados evolutivos (Alambic e SQLAlchemy)
