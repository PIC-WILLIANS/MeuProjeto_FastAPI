from sqlalchemy import Column, Integer, String
from database import Base

class Item (Base):
    __tablename__ = "itens"

    id = Column(Integer, primary_key=True)
    nome = Column(String,)

