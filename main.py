from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI(title="Mon API CRUD")

# --- Le "schéma" : ce à quoi doit ressembler un item ---
class Item(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: int

class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: int

# --- Notre "base de données" : une simple liste en mémoire ---
items_db: List[Item] = []
next_id = 1

# --- CREATE : ajouter un item ---
@app.post("/items/", response_model=Item)
def create_item(item: ItemCreate):
    global next_id
    new_item = Item(id=next_id, name=item.name, description=item.description, price=item.price)
    items_db.append(new_item)
    next_id += 1
    return new_item

# --- READ : lister tous les items ---
@app.get("/items/", response_model=List[Item])
def read_items():
    return items_db

# --- READ : récupérer un seul item par son id ---
@app.get("/items/{item_id}", response_model=Item)
def read_item(item_id: int):
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item non trouvé")

# --- UPDATE : modifier un item existant ---
@app.put("/items/{item_id}", response_model=Item)
def update_item(item_id: int, updated_item: ItemCreate):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db[index] = Item(id=item_id, name=updated_item.name,
                                    description=updated_item.description,
                                    price=updated_item.price)
            return items_db[index]
    raise HTTPException(status_code=404, detail="Item non trouvé")

# --- DELETE : supprimer un item ---
@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    for index, item in enumerate(items_db):
        if item.id == item_id:
            items_db.pop(index)
            return {"message": "Item supprimé"}
    raise HTTPException(status_code=404, detail="Item non trouvé")