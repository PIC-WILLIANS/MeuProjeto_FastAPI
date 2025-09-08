from fastapi import FastAPI,HTTPException

app = FastAPI()

lista_itens = ["celular", "notebook"]

@app.get("/")
def home():
    return lista_itens

@app.post("/itens")
def criar_item(nome_item: str):
    lista_itens.append(nome_item)
    return nome_item

@app.put("/itens/{item_id}")
def atualizar_item(item_id: int, nome_item: str):
    if item_id < len(lista_itens):
        lista_itens[item_id] = nome_item
        return {"atualização":f"id: {item_id} nome: {nome_item}"}
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} não encontrado")

@app.get("/itens/{item_id}")
def item(item_id: int):
    if item_id < len(lista_itens):
        return {"id": item_id, "nome": lista_itens[item_id]}
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} não encontrado")
    
@app.delete("/itens/{item_id}")
def delete_item(item_id: int):
    if item_id < len(lista_itens):
        item_deletado = lista_itens.pop(item_id)
        return {f"id:{item_id} nome: {item_deletado} deletado"}
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} não encontrado")