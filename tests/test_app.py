from http import HTTPStatus
from fastapi.testclient import TestClient

from fastapi_data_extractor.app import app


def test_root_must_return_hello_world():
    '''
    Esse teste tem 3 etapas (AAA)
    - A: Arrange/Arranjo: line 13
    - A: Act/Agir: line 15
    - A: Assert/Garantir: line 17
    '''
    client = TestClient(app)

    response = client.get('/')

    assert response.json() == {'message': 'Hello World!'}
    assert response.status_code == HTTPStatus.OK
