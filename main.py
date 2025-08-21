from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel


items = ["a","d","d","e","f","g","h","i","j","k"]
app = FastAPI()

class Item(BaseModel):
    text: str
    is_done: bool = False


@app.get("/")
def root():
    return {"message": "Bienvenue"}

@app.post("/items") 
def create_item(item: Item):
    items.append(item)
    return {"message": "Item created", "item": items } 

@app.get("/items/{item_id}", response_model=Item)
def get_item(item_id: int) ->Item:
    if item_id <len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail="Item not found")
    
@app.get("/items", response_model=list[Item])
def get_all_items(limit: int = 10, offset: int = 0):

    return   items[0:limit]