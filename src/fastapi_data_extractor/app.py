from http import HTTPStatus

from fastapi import Depends, FastAPI, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from fastapi_data_extractor.database import get_session
from fastapi_data_extractor.models import User
from fastapi_data_extractor.schemas import Message, Token, UserList, UserPublicSchema, UserSchema
from fastapi_data_extractor.security import (
    create_access_token,
    get_current_user,
    get_password_hash,
    verify_password,
)

app = FastAPI(title='FastAPI Rest')


@app.get('/')
def read_root():
    return {'message': 'Hello World!'}


@app.post('/user', status_code=HTTPStatus.CREATED, response_model=UserPublicSchema)
def create_user(user: UserSchema, session=Depends(get_session)):

    db_user: User | None = session.scalar(select(User).where((User.username == user.username) | (User.email == user.email)))

    if db_user:
        if db_user.username == user.username:
            raise HTTPException(detail='field username already exists', status_code=HTTPStatus.CONFLICT)
        elif db_user.email == user.email:
            raise HTTPException(detail='field email already exists', status_code=HTTPStatus.CONFLICT)

    db_user = User(username=user.username, email=user.email, password=get_password_hash(user.password))
    session.add(db_user)  # adiciona na sessão
    session.commit()  # efetivar a transação
    session.refresh(db_user)  # porque os campos id e createdAt vão ser criados automaticamente pelo banco

    return db_user


@app.get('/user', status_code=HTTPStatus.OK, response_model=UserList)
def read_users(offset: int = 0, limit: int = 10, session: Session = Depends(get_session), current_user=Depends(get_current_user)):

    db_user = session.scalars(select(User).limit(limit).offset(offset))
    return {'users': db_user}


@app.put('/user/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema)
def update_users(user: UserSchema, user_id: int, session: Session = Depends(get_session),
    current_user: User = Depends(get_current_user)):

    if current_user.id != user_id:
        raise HTTPException(
            status_code=HTTPStatus.FORBIDDEN, detail='Not enough permissions'
        )

    # Se passar da condição, atualiza user
    try:
        current_user.username = user.username
        current_user.email = user.email
        current_user.password = get_password_hash(user.password)

        session.add(current_user)
        session.commit()
        session.refresh(current_user)

        return current_user

    except IntegrityError:
        raise HTTPException(status_code=HTTPStatus.CONFLICT, detail='Username or Email already exists')


@app.delete('/user/{user_id}', status_code=HTTPStatus.OK, response_model=Message)
def delete_user(user_id: int, session: Session = Depends(get_session), current_user: User = Depends(get_current_user)):

    if current_user.id != user_id:
        raise HTTPException(
            status_code=HTTPStatus.FORBIDDEN, detail='Not enough permissions'
        )

    session.delete(current_user)
    session.commit()

    return {'message': 'user deleted'}


@app.post('/token', response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(get_session)):

    # busca user no BD - No formulário a semântica é username para o campo de login, mas podemos usar email
    user = session.scalar(select(User).where(User.email == form_data.username))

    if not user:
        raise HTTPException(status_code=HTTPStatus.UNAUTHORIZED, detail='Incorrect email or password')

    if not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=HTTPStatus.UNAUTHORIZED, detail='Incorrect email or password')

    access_token = create_access_token({'sub': user.email})
    return {'access_token': access_token, 'token_type': 'Bearer'}
