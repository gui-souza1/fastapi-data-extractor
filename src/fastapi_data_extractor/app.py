from http import HTTPStatus
from fastapi import FastAPI
from fastapi_data_extractor.schemas import UserSchema

app = FastAPI()


@app.get('/')
def read_root():
    return {'message': 'Hello World!'}

@app.post('/user', status_code=HTTPStatus.CREATED)
def create_user(user: UserSchema):
    return user
