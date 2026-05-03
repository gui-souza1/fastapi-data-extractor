from http import HTTPStatus

from fastapi_data_extractor.schemas import UserPublicSchema


# GET| /
def test_root_must_return_hello_world(client):
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange/Arranjo: @pytest.fixture (tests/conftest.py)
    - A: Act/Agir: response  (line 21)
    - A: Assert/Garantir: lines [23,24]
    """
    response = client.get('/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'Hello World!'}


# POST| /user
def test_create_user(client):
    """
    Test Triple A (AAA)
    - A: Arrange/Arranjo: @pytest.fixture (tests/conftest.py)
    - A: Act/Agir: response (line 34)
    - A: Assert/Garantir: (lines [36,37])
    """
    response = client.post('/user', json={'username': 'teste', 'email': 'teste@gmail.com', 'password': 'password123'})

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {'username': 'teste', 'email': 'teste@gmail.com', 'id': 1}


# GET| /user
def test_read_user(client):
    """
    Test Triple A (AAA)
    - A: Arrange/Arranjo: @pytest.fixture (tests/conftest.py)
    - A: Act/Agir: response (line 37)
    - A: Assert/Garantir: (lines [39,40])
    """
    response = client.get('/user')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': []}


def test_read_user_with_users(client, user):
    user_schema = UserPublicSchema.model_validate(user).model_dump()
    response = client.get('/user/')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'users': [user_schema]}


# PUT| /user/{user_id}
def test_update_user(client, user):
    """
    Test Triple A (AAA)
    - A: Arrange/Arranjo: @pytest.fixture (tests/conftest.py)
    - A: Act/Agir: response (line 49)
    - A: Assert/Garantir: (lines [36,37])
    """
    response = client.put('/user/1', json={'username': 'bob', 'email': 'bob@gmail.com', 'password': '321'})

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'username': 'bob', 'email': 'bob@gmail.com', 'id': 1}


# DELETE| /user/{user_id}
def test_delete_user(client, user):
    """
    Test Triple A (AAA)
    - A: Arrange/Arranjo: @pytest.fixture (tests/conftest.py)
    - A: Act/Agir: response (line 66)
    - A: Assert/Garantir: (lines [67,68])
    """

    response = client.delete('/user/1')
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {'message': 'user deleted'}


def test_update_integrity_error(client, user):
    # Criando um registro para "fausto"
    client.post('/user',
        json={
            'username': 'fausto',
            'email': 'fausto@example.com',
            'password': 'secret',
        },
    )

    # Alterando o user.username das fixture para fausto
    response_update = client.put(f'/user/{user.id}',
        json={
            'username': 'fausto',
            'email': 'bob@example.com',
            'password': 'mynewpassword',
        },
    )

    assert response_update.status_code == HTTPStatus.CONFLICT
    assert response_update.json() == {
        'detail': 'Username or Email already exists'
    }
