from dataclasses import asdict

from sqlalchemy import select

from fastapi_data_extractor.models import User


def test_create_user(session, mock_db_time):
    with mock_db_time(model=User) as time:
        new_user = User(username='test', email='teste@gmail.com', password='123')

        session.add(new_user)
        session.commit()

    user = session.scalar(select(User).where(User.username == 'test'))

    assert asdict(user) == {'id': user.id, 'username': 'test', 'email': 'teste@gmail.com', 'password': '123', 'created_at': time}
