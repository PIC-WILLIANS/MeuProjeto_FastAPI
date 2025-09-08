from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Url do Banco
DATABASE_URL = "sqlite:///./itens.db"

#Cria a engine
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

#Cria a session
session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#base para os modelos
Base = declarative_base()