from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, registry  # Aplica o mapeamento relacional agnóstico do banco de dados

table_registry = registry()


@table_registry.mapped_as_dataclass
class User:  # User: Objeto python que representa uma tabela no BD (modelado para ser compatível).
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    username: Mapped[str] = mapped_column(unique=True)
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(init=False, server_default=func.now())


# lvalue: copiamos os atributos do nosso BD(mepeado); rvalue: criamos as restrições
# Mapped: Precismos usar pois em username,por exemplo, python trata o tipo como string e o banco como varchar.
