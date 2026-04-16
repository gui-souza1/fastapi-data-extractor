from http import HTTPStatus

from fastapi import FastAPI, HTTPException

from fastapi_data_extractor.schemas import (
    UserDBSchema,
    UserList,
    UserPublicSchema,
    UserSchema,
)

app = FastAPI(title='Eu quero migrar de api Graphql')

database = []


@app.get('/')
def read_root():
    return {'message': 'Hello World!'}


@app.post('/user', status_code=HTTPStatus.CREATED, response_model=UserPublicSchema)
def create_user(user: UserSchema):
    user_with_id = UserDBSchema(
        # username = user.username,
        # email = user.email,
        # password = user.password,
        **user.model_dump(),
        id=(len(database) + 1),
    )

    database.append(user_with_id)

    return user_with_id


@app.get('/user', status_code=HTTPStatus.OK, response_model=UserList)
def read_users():
    return {'users': database}

@app.put('/user/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema)
def update_users(user: UserSchema, user_id: int):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="Error: Not Found (404). id não se encontra na lista do database")
    user_with_id = UserDBSchema(**user.model_dump(), id=user_id)
    database[user_id - 1] = user_with_id
    return user_with_id


@app.delete('/user/{user_id}', status_code=HTTPStatus.OK, response_model=UserPublicSchema)
def delete_user(user_id: int):
    if user_id < 1 or user_id > len(database):
        raise HTTPException(status_code=HTTPStatus.NOT_FOUND, detail="Error: Not Found (404). id não se encontra na lista do database")
    return database.pop(user_id - 1)
