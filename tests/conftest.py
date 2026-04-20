from contextlib import contextmanager
from datetime import datetime

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session

from fastapi_data_extractor.app import app
from fastapi_data_extractor.models import table_registry


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def session():
    engine = create_engine('sqlite:///:memory:')  # Cria conexão com o banco de dados
    table_registry.metadata.create_all(engine)  # Cria a tabela que queremos

    with Session(engine) as session:
        yield session  # Abrir uma sessão de troca entre o BD e o código, aqui é onde daremos intruções para o BD

    table_registry.metadata.drop_all(engine)  # !Tier down: Limpamos o banco de dados depois da execução de cada registro de teste


@contextmanager  # gerenciador de contexto
def _mock_db_time(model, time=datetime(2026, 4, 16)):
    def fake_time_hook(mapper, conection, target):
        if hasattr(target, 'created_at'):
            target.created_at = time

    event.listen(model, 'before_insert', fake_time_hook)

    yield time

    event.remove(model, 'before_insert', fake_time_hook)


@pytest.fixture
def mock_db_time():
    return _mock_db_time
