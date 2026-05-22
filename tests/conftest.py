from contextlib import contextmanager
from datetime import datetime
from pathlib import Path

import pytest
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from fastapi_data_extractor.app import app
from fastapi_data_extractor.database import get_session
from fastapi_data_extractor.models import User, table_registry
from fastapi_data_extractor.security import get_password_hash

load_dotenv(Path(__file__).resolve().parent.parent / 'src/fastapi_data_extractor/.env')


# fixtures: mecanismo do pytest para preparar contexto reutilizável para testes
@pytest.fixture
def client(session):
    def get_session_override():
        return session

    with TestClient(app) as client:
        app.dependency_overrides[get_session] = get_session_override
        yield client

    app.dependency_overrides.clear()


@pytest.fixture
def session():
    engine = create_engine('sqlite:///:memory:', connect_args={'check_same_thread': False}, poolclass=StaticPool)  # Cria conexão com o banco de dados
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


@pytest.fixture
def user(session: Session):
    password = '123'
    user = User(
        username='teste',
        email='teste@gmail.com',
        password=get_password_hash(password),  # faz persisitir no BD a senha hash e não mais a senha limpa
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    user.clean_password = password

    return user


# Todo teste que precisarmos de um token podemos passar esse token pois ele foi gerado por essa fixture
@pytest.fixture
def token(client, user):
    response = client.post('/token', data={'username': user.email, 'password': user.clean_password})

    return response.json()['access_token']
