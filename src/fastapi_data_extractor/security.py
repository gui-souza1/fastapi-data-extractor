from fastapi_data_extractor.database import get_session
from fastapi_data_extractor.models import User

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from http import HTTPStatus

from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt import DecodeError, decode, encode
from pwdlib import PasswordHash

from sqlalchemy import select
from sqlalchemy.orm import Session



SECRET_KEY = 'your-secret-key'  # provisório
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE_MINUTES = 30


pwd_context = PasswordHash.recommended()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='token')


# Pega a senha bruta e gera o hash
def get_password_hash(password: str):
    return pwd_context.hash(password)


# criptografa a senha de novo e compara o hash resultado com o hash gerado anteriormente
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)


# recebe as claimns(payload) que queremos assinar
def create_access_token(data: dict):  # data = {'sub': 'email', ...}
    to_encode = data.copy()

    # Adiciona um tempo de 30 min para expiração
    expire = datetime.now(tz=ZoneInfo('UTC')) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({'exp': expire})

    encoded_jwt = encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    return encoded_jwt


def get_current_user(
    session: Session = Depends(get_session),
    token: str = Depends(oauth2_scheme)):
    
    credentials_exception = HTTPException(  
        status_code=HTTPStatus.UNAUTHORIZED,
        detail='Could not validate credentials',
        headers={'WWW-Authenticate': 'Bearer'},
    )

    try:   
        payload = decode(token, SECRET_KEY, algorithms=[ALGORITHM])          
        subject_email = payload.get('sub')
       
        if not subject_email:    
            raise credentials_exception  
    except DecodeError:    
        raise credentials_exception  
    
    user = session.scalar(
        select(User).where(User.email == subject_email)
    )

    if not user:
        raise credentials_exception
    
    return user
