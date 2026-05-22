from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from fastapi_data_extractor.settings import Settings

engine = create_engine(Settings().DATABASE_URL)  # fábrica de conexões + configuração de acesso ao banco sqlite


def get_session():
    with Session(engine) as session:  # tubos de conexão
        yield session
