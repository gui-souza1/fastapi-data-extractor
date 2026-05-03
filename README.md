# FastAPI - Fundamentos e Setup profissional

> Projeto Prático de desenvolvimento em FastAPI.

- Todos os créditos desse projeto ao _Eduardo Mendes_ pelo conteúdo incrível do _"FastAPI do Zero"_ !!!

[Link oficial do conteúdo](https://fastapidozero.dunossauro.com/estavel/)

- Projeto final com base nesse repositório feito em: 

[Link do Projeto Final]

[![Python](https://img.shields.io/badge/Python-3.12-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com)
[![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0-red.svg)](https://www.sqlalchemy.org)
[![Alembic](https://img.shields.io/badge/Alembic-migrations-orange.svg)](https://alembic.sqlalchemy.org)

---
## Resources:
**a) toolkit desenvolvimento**
- **poetry**: Gerenciador de dependências e ambientes virtuais Python. Possui por padrão os arquivos /poetry.lock e /pyproject.toml
- **pytest**: Ferramenta para escrever e executar testes unitários.
- **ruff**: Uma ferramenta que tem duas funções no nosso código:
    1. Um analisador estático de código (um linter), para dizer se não estamos infringindo alguma boa prática de programação;
    2. Um formatador de código. Para seguirmos um estilo único de código. Vamos nos basear na PEP-8.
- **taskipy**: ferramenta usada para criar atalhos de comandos.

!OBS: Para instalar essas ferramentas (exclusivas para desenvolvimento), vamos usar um grupo (--group dev) do poetry focado nelas, asssim elas não serão instaladas quando nossa aplicação estiver em produção.

**b) bibliotecas e frameworks**
- FastAPI
- Pydantic
- SQLAlchemy
- Alembic

## Local Setup
- O Projeto foi definido para aceitar Python a partir da versão ´3.12.x´.
- Caso não tenha poetry instalado em sua máquina, segue o passo a passo de intalação(linux/macos):
```bash
pip install pipx
pipx install poetry
pipx ensurepath
exec bash # Se windows: pular esse comando, fechar e abrir o powershell

poetry config virtualenvs.in-project true

poetry config --list # Confira se deu certo a configuração
```

- Após clonar o repositório, e estar dentro da pasta do projeto:
```bash
poetry install # Confira se as dependências foram instaladas em /pyproject.py

poetry env use 3.12 
poetry env info # Confira detalhes do ambiente virtual
poetry env list # Confirme se ele está ativado
poetry config virtualenvs.in-project true
```

- Adicione ao pyproject.toml:
```bash
[tool.ruff]
line-length = 79
extend-exclude = ['migrations']

[tool.ruff.lint]
preview = true
select = ['I', 'F', 'E', 'W', 'PL', 'PT']

[tool.ruff.format]
preview = true
quote-style = 'single'

[tool.pytest.ini_options]
pythonpath = "."
addopts = '-p no:warnings'

[tool.taskipy.tasks]
lint = 'ruff check'
pre_format = 'ruff check --fix'
format = 'ruff format'
run = 'fastapi dev app.py'
pre_test_v = 'task lint'
test_v = 'pytest --cov=fastapi_data_extractor -v'
test_vv = 'pytest -s -x --cov=src\fastapi_data_extractor/ -vv'
coverage = 'coverage html'
```

## Usage
- Principais comandos:
``` bash
poetry run task format  # formatar o código, se o linter reclamar
```
``` bash
poetry run task run  # executa aplicação FastAPI
```
``` bash
poetry run task lint  # checar formatação
```

## Testing 
_! Remember to be in **/tests directory**._
- Executar módulos `test_...` :

``` bash
poetry run task test_v
```
``` bash
poetry run task test_vv
```

-> The output will look like:
<details>
<summary>All checks passed!</summary>

    ```bash
    ===================================================== test session starts =====================================================
    platform linux -- Python 3.12.3, pytest-9.0.3, pluggy-1.6.0 -- /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/.venv/bin/python
    cachedir: .pytest_cache
    rootdir: /home/guilherme/Documents/Projects/Python/fastapi-data-extractor
    configfile: pyproject.toml
    plugins: anyio-4.13.0, cov-7.1.0
    collected 6 items                                                                                                             

    test_app.py::test_root_must_return_hello_world PASSED                                                                   [ 16%]
    test_app.py::test_create_user PASSED                                                                                    [ 33%]
    test_app.py::test_read_user PASSED                                                                                      [ 50%]
    test_app.py::test_update_user PASSED                                                                                    [ 66%]
    test_app.py::test_delete_user PASSED                                                                                    [ 83%]
    test_db.py::test_create_user PASSED                                                                                     [100%]

    ======================================================= tests coverage ========================================================
    _______________________________________ coverage: platform linux, python 3.12.3-final-0 _______________________________________

    Name                                                                                                      Stmts   Miss  Cover
    -----------------------------------------------------------------------------------------------------------------------------
    /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/src/fastapi_data_extractor/__init__.py       0      0   100%
    /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/src/fastapi_data_extractor/app.py           28      2    93%
    /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/src/fastapi_data_extractor/models.py        12      0   100%
    /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/src/fastapi_data_extractor/schemas.py       15      0   100%
    /home/guilherme/Documents/Projects/Python/fastapi-data-extractor/src/fastapi_data_extractor/settings.py       5      5     0%
    -----------------------------------------------------------------------------------------------------------------------------
    TOTAL                                                                                                        60      7    88%
    ====================================================== 6 passed in 0.63s ======================================================
    ```

</details>

- Acesso à paginação de cobertura dos testes:
``` bash
poetry run task coverage
```