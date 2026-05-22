from http import HTTPStatus

from jwt import decode

from fastapi_data_extractor.security import ALGORITHM, SECRET_KEY, create_access_token


def test_jwt():
    data = {'test': 'test'}
    token = create_access_token(data)

    decoded_data = decode(token, SECRET_KEY, algorithms=[ALGORITHM])

    assert decoded_data['test'] == data['test']
    assert 'exp' in decoded_data  # Testa se o valor 'exp' foi adicionado ao token


def test_jwt_invalid_token(client):

    response = client.delete('/user/1', headers={'Authorization': 'Bearer token-invalido'})

    assert response.status_code == HTTPStatus.UNAUTHORIZED
    assert response.json() == {'detail': 'Could not validate credentials'}
