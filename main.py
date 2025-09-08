from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session 

import models, schema
from database import engine, session_local

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


#abre e fecha sessão 
def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

@app.get ("/itens", response_model=list[schema.Item])
def  lista_item(db: Session = Depends(get_db)):
    itens = db.query(models.Item).all()
    return itens

@app.post("/itens", response_model=schema.Item)
def criar_item(item: schema.ItemCreate, db: Session = Depends(get_db)):
    novo_item = models.Item(nome = item.nome)
    db.add(novo_item)
    db.commit()
    db.refresh(novo_item)
    return novo_item

@app.delete("/itens/{item_id}", response_model=schema.Item)
def deletar_item(item_id: int, db: Session = Depends(get_db)):
    consulta = db.query(models.Item).filter(models.Item.id == item_id).first()
    if consulta is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} não encontrado")
    db.delete(consulta)
    db.commit()
    return consulta

@app.put("/itens/{item_id}", response_model=schema.Item)
def atualizar_item(item_id: int,item: schema.ItemCreate, db: Session = Depends(get_db)):
    consulta = db.query(models.Item).filter(models.Item.id == item_id).first()
    if consulta is None:
        raise HTTPException(status_code=404, detail=f"Item {item_id} não encontrado")
    consulta.nome = item.nome
    db.commit()
    db.refresh(consulta)
    return consulta