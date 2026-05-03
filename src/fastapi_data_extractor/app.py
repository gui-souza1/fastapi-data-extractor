from fastapi_data_extractor.schemas import (
    Message,
    UserList,
    UserPublicSchema,
    UserSchema,
)

from fastapi_data_extractor.database import get_session

from fastapi_data_extractor.models import User

from http import HTTPStatus

from fastapi import Depends, FastAPI, HTTPException

from sqlalchemy import select

from sqlalchemy.orm import Session

from sqlalchemy.exc import IntegrityError


app = FastAPI(title='FastAPI Rest')


@app.get('/')
def read_root():
    return {'message': 'Hello World!'}


@app.post('/user', status_code=HTTPStatus.CREATED, response_model=UserPublicSchema)
def create_user(user: UserSchema, session=Depends(get_session)):                  

    db_user: User | None = session.scalar(select(User).where(
         (User.username == user.username) | ( User.email == user.email) ))

    if db_user:
        if db_user.username == user.username:
            raise HTTPException(detail="field username already exists", status_code=HTTPStatus.CONFLICT)
        elif db_user.email == user.email:
            raise HTTPException(detail="field email already exists", status_code=HTTPStatus.CONFLICT)
        
    db_user = User(     #**user.model_dump()
        username=user.username,
        email=user.email,
        password=user.password
    )
    session.add(db_user)        # adiciona na sessão
    session.commit()            # efetivar a transação
    session.refresh(db_user)    # porque os campos id e createdAt vão ser criados automaticamente pelo banco

    return db_user


@app.get('/user', status_code=HTTPStatus.OK, response_model=UserList)
def read_users(
    offset:int=0,
    limit:int=10,
    session: Session=Depends(get_session)):

    db_user = session.scalars(
        select(User).limit(limit).offset(offset)
        )
    return {'users': db_user}


@app.put('/user/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema)
def update_users(user: UserSchema, user_id: int, session: Session=Depends(get_session)):
    db_user: User | None = session.scalar(select(User).where(User.id == user_id))

    # Se não encontrar o user retorna erro 404
    if not db_user:
        raise HTTPException(detail="User not found.", status_code=HTTPStatus.NOT_FOUND)

    # Se passar da condição, atualiza user
    try:
        db_user.username = user.username
        db_user.email = user.email
        db_user.password = user.password

        session.add(db_user)
        session.commit()
        session.refresh(db_user)

        return db_user
    
    except IntegrityError:
        raise HTTPException(
            status_code=HTTPStatus.CONFLICT,
            detail='Username or Email already exists'
        )


@app.delete('/user/{user_id}', status_code=HTTPStatus.OK, response_model=Message)
def delete_user(user_id: int, session: Session=Depends(get_session)):
    db_user = session.scalar(select(User).where(User.id == user_id))

    if not db_user:
        raise HTTPException(detail='User not found', status_code=HTTPStatus.NOT_FOUND)
    
    session.delete(db_user)
    session.commit()

    return {'message':'user deleted'}